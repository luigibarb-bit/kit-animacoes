---
name: frase
description: Frase com botão. Uma frase em que a palavra principal vira botão. Use quando a pessoa escrever /frase ou pedir uma animação desse estilo.
---

# Frase com botão

Uma frase em que a palavra principal vira botão.

## Como fazer

1. Copie `animacoes/frase/dados.json` para `minhas-animacoes/frase/dados.json` e troque só o que a pessoa pediu.
2. Tire a folha com seis momentos e mostre para ela:
   `python animacoes/frase/gravar.py minhas-animacoes/frase/dados.json minhas-animacoes/frase/folha.jpg --folha`
3. Olhe a folha você mesmo antes: texto cortado, palavra errada, coisa em cima de coisa. Corrija e tire outra.
4. Só grave o vídeo quando a pessoa disser que pode:
   `python animacoes/frase/gravar.py minhas-animacoes/frase/dados.json minhas-animacoes/frase/frase.mp4`

Leva de 1 a 5 minutos, conforme o computador.

## O que dá para mudar

Os campos e o valor de cada um, como estão em `animacoes/frase/modelo.html`:

```js
{antes:'Corta as',destaque:'pausas',depois:'',icone:'pausa',cor:'#1f7bff',fundo:'#e9f3ff',texto:'#0c1f45'}
```

Coloque no `dados.json` só os campos que mudam. O que faltar usa o valor acima.

## Regras

- Precisa de `pip install playwright imageio-ffmpeg` e do Chrome ou Edge. Se faltar, diga o que falta e o tamanho, e espere o ok antes de instalar.
- O vídeo sai em 1920x1080, 30 quadros por segundo, sem som.
- Não mude a câmera, a luz nem o tempo, a não ser que a pessoa peça.
- Se ela quiser outro assunto, copie o modelo para a pasta dela e mude a cópia. Não mexa no original.
