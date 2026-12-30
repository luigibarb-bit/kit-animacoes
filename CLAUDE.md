# Kit de animações

Fale com a pessoa em português simples, sem termo técnico. Ela pode nunca ter usado programação.

## Quando pedirem para conferir o computador

Confira, sem instalar nada:

1. **Python 3.9 ou mais novo:** `python --version`. No Windows, tente também `py --version`. No Mac, `python3 --version`. Use nos comandos o que funcionar.
2. **Google Chrome ou Microsoft Edge** instalado.
3. **Playwright:** `python -c "import playwright"`. Só o pacote do Python, sem baixar navegador: o kit usa o Chrome ou o Edge.
4. **ffmpeg:** o programa `ffmpeg` ou o pacote `imageio-ffmpeg`. Um dos dois basta.

Mostre uma lista curta do que tem e do que falta, com o tamanho e a origem de cada download. Espere o ok. Só depois instale: `python -m pip install playwright imageio-ffmpeg`.

## As animações

`/mapa` `/jornal` `/contador` `/celular` `/teclas` `/frase` `/cartoes` `/rota`

Cada uma tem as instruções em `.claude/skills/<nome>/SKILL.md` e os arquivos em `animacoes/<nome>/`.

- Trabalhe sempre em `minhas-animacoes/<nome>/`. Não mude os originais.
- Primeiro a folha com seis momentos, depois o vídeo, e só quando a pessoa disser que pode gravar.
- Não invente número, data nem fato. Pergunte ou confira.
- Rode os comandos a partir da pasta do kit.
