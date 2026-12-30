---
name: contador
description: Contador. O número corre, freia e para no valor certo. Use quando a pessoa escrever /contador ou pedir uma animação desse estilo.
---

# Contador

O número corre, freia e para no valor certo.

## Como fazer

1. Copie `animacoes/contador/dados.json` para `minhas-animacoes/contador/dados.json` e troque só o que a pessoa pediu.
2. Tire a folha com seis momentos e mostre para ela:
   `python animacoes/contador/gravar.py minhas-animacoes/contador/dados.json minhas-animacoes/contador/folha.jpg --folha`
3. Olhe a folha você mesmo antes: texto cortado, palavra errada, coisa em cima de coisa. Corrija e tire outra.
4. Só grave o vídeo quando a pessoa disser que pode:
   `python animacoes/contador/gravar.py minhas-animacoes/contador/dados.json minhas-animacoes/contador/contador.mp4`

Leva de 1 a 5 minutos, conforme o computador.

## O que dá para mudar

Os campos e o valor de cada um, como estão em `animacoes/contador/modelo.html`:

```js
{titulo:'MARCO DO CANAL',numero:1000,passo:100,legenda:'Primeiros mil inscritos',prefixo:'',sufixo:'',cor:'#c98a5b',fundo:'#0a0a0a',texto:'#ffffff'}
```

Coloque no `dados.json` só os campos que mudam. O que faltar usa o valor acima.

## Regras

- Precisa de `pip install playwright imageio-ffmpeg` e do Chrome ou Edge. Se faltar, diga o que falta e o tamanho, e espere o ok antes de instalar.
- O vídeo sai em 1920x1080, 30 quadros por segundo, sem som.
- Não mude a câmera, a luz nem o tempo, a não ser que a pessoa peça.
- Se ela quiser outro assunto, copie o modelo para a pasta dela e mude a cópia. Não mexa no original.
