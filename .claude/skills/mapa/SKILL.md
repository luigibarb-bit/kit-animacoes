---
name: mapa
description: Mapa em relevo. Um estado do Brasil ou um país sobe do chão, com alfinete e título. Use quando a pessoa escrever /mapa ou pedir uma animação desse estilo.
---

# Mapa em relevo

Um estado do Brasil ou um país sobe do chão, com alfinete e título.

## Como fazer

1. Copie `animacoes/mapa/dados.json` para `minhas-animacoes/mapa/dados.json` e troque só o que a pessoa pediu.
2. Tire a folha com seis momentos e mostre para ela:
   `python animacoes/mapa/gravar.py minhas-animacoes/mapa/dados.json minhas-animacoes/mapa/folha.jpg --folha`
3. Olhe a folha você mesmo antes: texto cortado, palavra errada, coisa em cima de coisa. Corrija e tire outra.
4. Só grave o vídeo quando a pessoa disser que pode:
   `python animacoes/mapa/gravar.py minhas-animacoes/mapa/dados.json minhas-animacoes/mapa/mapa.mp4`

Leva de 1 a 5 minutos, conforme o computador.

## O que dá para mudar

Os campos e o valor de cada um, como estão em `animacoes/mapa/modelo.html`:

```js
{lugar:'BA',nome:'',titulo:'',texto:'',estilo:'terra',cor:'#ffcf3f'}
```

`lugar` é a sigla ou o nome de um estado do Brasil, ou o nome de um país. Cidade e região não funcionam.

Coloque no `dados.json` só os campos que mudam. O que faltar usa o valor acima.

## Regras

- Precisa de `pip install playwright imageio-ffmpeg` e do Chrome ou Edge. Se faltar, diga o que falta e o tamanho, e espere o ok antes de instalar.
- O vídeo sai em 1920x1080, 30 quadros por segundo, sem som.
- Não mude a câmera, a luz nem o tempo, a não ser que a pessoa peça.
- Se ela quiser outro assunto, copie o modelo para a pasta dela e mude a cópia. Não mexa no original.
