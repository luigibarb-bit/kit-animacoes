---
name: cartoes
description: Cartões em fila. Lista de lugares, produtos ou opções, e o cursor escolhe um. Use quando a pessoa escrever /cartoes ou pedir uma animação desse estilo.
---

# Cartões em fila

Lista de lugares, produtos ou opções, e o cursor escolhe um.

## Como fazer

1. Copie `animacoes/cartoes/dados.json` para `minhas-animacoes/cartoes/dados.json` e troque só o que a pessoa pediu.
2. Tire a folha com seis momentos e mostre para ela:
   `python animacoes/cartoes/gravar.py minhas-animacoes/cartoes/dados.json minhas-animacoes/cartoes/folha.jpg --folha`
3. Olhe a folha você mesmo antes: texto cortado, palavra errada, coisa em cima de coisa. Corrija e tire outra.
4. Só grave o vídeo quando a pessoa disser que pode:
   `python animacoes/cartoes/gravar.py minhas-animacoes/cartoes/dados.json minhas-animacoes/cartoes/cartoes.mp4`

Leva de 1 a 5 minutos, conforme o computador.

## O que dá para mudar

Os campos e o valor de cada um, como estão em `animacoes/cartoes/modelo.html`:

```js
{titulo:'Para onde a gente vai?',botao:'Explorar',escolhido:4,cartoes:[{nome:'Pantanal',tipo:'rio',cor:'#2f7d5b'},{nome:'Rio de Janeiro',tipo:'mar',cor:'#e2703a'},{nome:'Chapada Diamantina',tipo:'serra',cor:'#7a4fc2'},{nome:'Lençóis Maranhenses',tipo:'duna',cor:'#1f9ac9'},{nome:'Fernando de Noronha',tipo:'mar',cor:'#1578b8'},{nome:'Serra Gaúcha',tipo:'serra',cor:'#2d8a6b'},{nome:'Amazônia',tipo:'rio',cor:'#1f7a43'}]}
```

Coloque no `dados.json` só os campos que mudam. O que faltar usa o valor acima.

## Regras

- Precisa de `pip install playwright imageio-ffmpeg` e do Chrome ou Edge. Se faltar, diga o que falta e o tamanho, e espere o ok antes de instalar.
- O vídeo sai em 1920x1080, 30 quadros por segundo, sem som.
- Não mude a câmera, a luz nem o tempo, a não ser que a pessoa peça.
- Se ela quiser outro assunto, copie o modelo para a pasta dela e mude a cópia. Não mexa no original.
