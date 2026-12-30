---
name: rota
description: Rota no mapa. Uma linha anda de um lugar ao outro e mede a distância. Use quando a pessoa escrever /rota ou pedir uma animação desse estilo.
---

# Rota no mapa

Uma linha anda de um lugar ao outro e mede a distância.

## Como fazer

1. Copie `animacoes/rota/dados.json` para `minhas-animacoes/rota/dados.json` e troque só o que a pessoa pediu.
2. Tire a folha com seis momentos e mostre para ela:
   `python animacoes/rota/gravar.py minhas-animacoes/rota/dados.json minhas-animacoes/rota/folha.jpg --folha`
3. Olhe a folha você mesmo antes: texto cortado, palavra errada, coisa em cima de coisa. Corrija e tire outra.
4. Só grave o vídeo quando a pessoa disser que pode:
   `python animacoes/rota/gravar.py minhas-animacoes/rota/dados.json minhas-animacoes/rota/rota.mp4`

Leva de 1 a 5 minutos, conforme o computador.

## O que dá para mudar

Os campos e o valor de cada um, como estão em `animacoes/rota/modelo.html`:

```js
{titulo:'De São Paulo a Salvador',unidade:' km',cor:'#1e4fd8',cor2:'#37b6d9',fundo:'#ece9e2',texto:'#14224a',pontos:[{nome:'São Paulo',valor:0},{nome:'Belo Horizonte',valor:586},{nome:'Vitória da Conquista',valor:1440},{nome:'Salvador',valor:1960}]}
```

Coloque no `dados.json` só os campos que mudam. O que faltar usa o valor acima.

## Regras

- Precisa de `pip install playwright imageio-ffmpeg` e do Chrome ou Edge. Se faltar, diga o que falta e o tamanho, e espere o ok antes de instalar.
- O vídeo sai em 1920x1080, 30 quadros por segundo, sem som.
- Não mude a câmera, a luz nem o tempo, a não ser que a pessoa peça.
- Se ela quiser outro assunto, copie o modelo para a pasta dela e mude a cópia. Não mexa no original.
