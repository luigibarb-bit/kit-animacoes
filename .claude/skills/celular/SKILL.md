---
name: celular
description: Celular com aviso. Um celular recebe um aviso de vidro. Bom para lançamento e lembrete. Use quando a pessoa escrever /celular ou pedir uma animação desse estilo.
---

# Celular com aviso

Um celular recebe um aviso de vidro. Bom para lançamento e lembrete.

## Como fazer

1. Copie `animacoes/celular/dados.json` para `minhas-animacoes/celular/dados.json` e troque só o que a pessoa pediu.
2. Tire a folha com seis momentos e mostre para ela:
   `python animacoes/celular/gravar.py minhas-animacoes/celular/dados.json minhas-animacoes/celular/folha.jpg --folha`
3. Olhe a folha você mesmo antes: texto cortado, palavra errada, coisa em cima de coisa. Corrija e tire outra.
4. Só grave o vídeo quando a pessoa disser que pode:
   `python animacoes/celular/gravar.py minhas-animacoes/celular/dados.json minhas-animacoes/celular/celular.mp4`

Leva de 1 a 5 minutos, conforme o computador.

## O que dá para mudar

Os campos e o valor de cada um, como estão em `animacoes/celular/modelo.html`:

```js
{titulo:'Hora de gravar',texto:'O vídeo novo começa em 5 minutos',icone:'camera',hora:'9:41',dia:'terça-feira, 29 de dezembro',cor:'#7a2bf0'}
```

Troque também `hora` e `dia`: eles aparecem na tela do celular.

Coloque no `dados.json` só os campos que mudam. O que faltar usa o valor acima.

## Regras

- Precisa de `pip install playwright imageio-ffmpeg` e do Chrome ou Edge. Se faltar, diga o que falta e o tamanho, e espere o ok antes de instalar.
- O vídeo sai em 1920x1080, 30 quadros por segundo, sem som.
- Não mude a câmera, a luz nem o tempo, a não ser que a pessoa peça.
- Se ela quiser outro assunto, copie o modelo para a pasta dela e mude a cópia. Não mexa no original.
