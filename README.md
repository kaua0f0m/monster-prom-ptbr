# Monster Prom — Tradução PT-BR

Tradução para português do Brasil do jogo **Monster Prom** (Beautiful Glitch, Steam).

> Tradução de fãs, sem fins lucrativos e sem vínculo com a Beautiful Glitch, **feita por IA (Claude Code), com as escolhas de nomes e o estilo definidos pelo criador**. Você precisa ter o jogo original na Steam. O instalador aplica patches na sua cópia do jogo, conferindo a versão antes.

## O que está traduzido

- Todas as falas (cerca de 33 mil), eventos, finais, epílogos, prólogo e a prova surpresa do começo.
- A loja (itens e falas da lojista), os avisos de desbloqueio e as legendas e o anuário da galeria.
- Lugares, grupos, programas, produtos e trocadilhos foram adaptados para o português. Os nomes dos personagens e as marcas reais ficam em inglês.
- Botões do menu, placas dos lugares, horários, caixas da semana, blocos de atributos, loja, desafio, selos e boa parte das figurinhas da prova foram redesenhados em português, no mesmo estilo.
- As fontes do jogo ganharam os acentos que faltavam (ã õ â ê ô á é í ó ú à ç), inclusive as fontes de bitmap dos títulos.

## Instalação (Windows)

1. Baixe o `MonsterProm-PTBR-vX.Y.Z.zip` na aba **Releases** e extraia.
2. Feche o jogo.
3. Execute `Instalar-MonsterProm-PTBR.exe` e escolha **1 — Instalar**. Leva um ou dois minutos.
4. Abra o jogo normalmente pela Steam.

O instalador encontra o jogo sozinho (biblioteca Steam); se não achar, ele pede a pasta que contém `MonsterProm.exe`. Antes de mexer em qualquer arquivo, ele confere se o jogo é a versão para a qual a tradução foi feita.

**Desinstalar:** rode o instalador de novo e escolha **2 — Restaurar**, ou use *Propriedades > Arquivos instalados > Verificar integridade* na Steam.

### Aviso do Windows / antivírus

O `.exe` não é assinado digitalmente. O Windows SmartScreen pode mostrar "O Windows protegeu o computador": clique em **Mais informações > Executar assim mesmo**. Se preferir não rodar o `.exe`, use o código-fonte, que faz a mesma coisa e só usa a biblioteca padrão do Python.

## Rodando pelo código-fonte

Requer Python 3.11+ no Windows. Não precisa instalar nada além do Python: os patches (cerca de 11 MB) já estão em `dados/`.

```bash
python instalar.py                 # menu interativo
python instalar.py instalar --jogo "E:\SteamLibrary\steamapps\common\Monster Prom"
python instalar.py restaurar
```

Para gerar o `.exe`: `compilar.bat`.

## Como funciona

A tradução muda arquivos de `MonsterProm_Data` (as cenas `level*`, o `resources.assets` e alguns `sharedassets*.assets`). Para cada um há um patch: uma lista de trechos para copiar do arquivo original do jogador (e do `.resS` dele, quando ajuda) e os bytes novos. O instalador confere o SHA-1 do original, aplica o patch, confere o SHA-1 do resultado e só então grava. Os originais ficam em `_backup_ptbr`, dentro da pasta do jogo.

Os textos traduzidos estão em `traducao/` (`falas.json`, `interface.json` e `loja_galeria.json`, só o português), para quem quiser revisar ou continuar o trabalho num fork. Para gerar patches novos (precisa do numpy): `python ferramentas-dev/gerar_patches.py <pasta_com_os_.orig> <MonsterProm_Data_traduzido>`.

## Ainda em inglês

- Algumas figurinhas da prova surpresa e alguns botões soltos, onde a arte invade a área do texto.
- Os nomes dos modos FIRST TERM e SECOND TERM, de propósito.
- Itens com texto dentro do desenho, capas de revista e anúncios de outros jogos.
- Feita para a build `20786767` da Steam. Se o jogo for atualizado, o instalador avisa e não mexe em nada.

## Créditos

- Criador: [kaua0f0m](https://kaua0f0m.github.io/monster-prom.html)
- Tradução: Claude Code, modelo de IA da Anthropic, com as escolhas de nomes e o estilo definidos pelo criador
- Jogo original: Beautiful Glitch

Código do instalador: licença MIT (`LICENSE`).
