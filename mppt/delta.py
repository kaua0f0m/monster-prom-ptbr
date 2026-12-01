"""Formato de patch simples, só com a biblioteca padrão (o mesmo da tradução de Emily is Away, para arquivos grandes).

Um patch é uma lista de operações sobre a "fonte" (o arquivo original do jogo, às vezes seguido do .resS dele):
  C (copiar)  -> trecho da fonte (posição, tamanho)
  I (inserir) -> bytes novos, que não existem na fonte
"""
import hashlib
import struct
import zlib

B = 32  # blocos indexados na fonte (de B em B); um trecho igual com 2*B bytes ou mais sempre é achado


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def gerar(fonte, novo, bloco=1 << 23):
    """Gera o patch. Usa o numpy (só aqui, não no instalador) para achar, em blocos de ~8 MB, as posições
    do arquivo novo que começam um trecho de 32 bytes igual a um bloco alinhado da fonte."""
    import numpy as np
    C1, C2, C3 = np.uint64(0x9E3779B97F4A7C15), np.uint64(0xC2B2AE3D27D4EB4F), np.uint64(0x165667B19E3779F9)
    def hashes(w):   # hash da janela de 32 bytes (4 palavras de 8) que começa em cada palavra
        n = len(w) - 3
        return w[:n] ^ (w[1:n + 1] * C1) ^ (w[2:n + 2] * C2) ^ (w[3:n + 3] * C3)
    nb = len(fonte) // B
    ws = np.frombuffer(fonte, "<u8", count=nb * 4)
    hs = ws[0::4] ^ (ws[1::4] * C1) ^ (ws[2::4] * C2) ^ (ws[3::4] * C3)
    ordem = np.argsort(hs, kind="stable"); hs_o = hs[ordem]; off_o = ordem.astype(np.int64) * B
    del ws, hs, ordem
    n, m = len(novo), len(fonte)
    def candidatos(ini, fim):
        sub = novo[ini:min(fim + B, n)]
        P, S = [], []
        for k in range(8):
            cnt = (len(sub) - k) // 8
            if cnt < 4 or not len(hs_o):
                continue
            h = hashes(np.frombuffer(sub, "<u8", count=cnt, offset=k))
            ps = np.minimum(np.searchsorted(hs_o, h), len(hs_o) - 1)
            q = np.nonzero(hs_o[ps] == h)[0]
            P.append(ini + k + 8 * q); S.append(off_o[ps[q]])
        if not P:
            return np.empty(0, np.int64), np.empty(0, np.int64)
        P, S = np.concatenate(P), np.concatenate(S)
        o = np.argsort(P, kind="stable")
        return P[o], S[o]
    nv, fv = memoryview(novo), memoryview(fonte)
    out, z = [], zlib.compressobj(6)
    emit = lambda b: out.append(z.compress(b))
    i = lit = 0
    for ini in range(0, n, bloco):
        P, S = candidatos(ini, min(ini + bloco, n))
        x = int(np.searchsorted(P, i))
        while x < len(P):
            c, j = int(P[x]), int(S[x])
            if c + B > n or nv[c:c + B] != fv[j:j + B]:
                x += 1
                continue
            a, b = c, j
            while a > lit and b > 0 and novo[a - 1] == fonte[b - 1]:
                a -= 1; b -= 1
            e, f, passo = c + B, j + B, 64
            while passo:   # avança comparando sem copiar: o passo dobra enquanto bate e cai pela metade quando não bate
                if e + passo <= n and f + passo <= m and nv[e:e + passo] == fv[f:f + passo]:
                    e += passo; f += passo; passo = min(passo * 2, 1 << 22)
                else:
                    passo //= 2
            if lit < a:
                emit(b"I" + struct.pack("<I", a - lit) + novo[lit:a])
            emit(b"C" + struct.pack("<II", b, e - a))
            i = lit = e
            x = int(np.searchsorted(P, i))
    if lit < n:
        emit(b"I" + struct.pack("<I", n - lit) + novo[lit:])
    out.append(z.flush())
    return b"".join(out)


def aplicar(fonte, patch):
    d, out, p = zlib.decompress(patch), bytearray(), 0
    while p < len(d):
        op = d[p:p + 1]; p += 1
        if op == b"C":
            j, k = struct.unpack_from("<II", d, p); p += 8
            out += fonte[j:j + k]
        elif op == b"I":
            (k,) = struct.unpack_from("<I", d, p); p += 4
            out += d[p:p + k]; p += k
        else:
            raise ValueError("patch corrompido")
    return bytes(out)
