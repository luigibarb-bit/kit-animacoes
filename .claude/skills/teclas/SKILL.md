---
name: teclas
description: Teclado de ícones. Teclas viram, acendem e o cursor clica na sua marca. Bom para aplicativo. Use quando a pessoa escrever /teclas ou pedir uma animação desse estilo.
---

# Teclado de ícones

Teclas viram, acendem e o cursor clica na sua marca. Bom para aplicativo.

## Como fazer

1. Copie `animacoes/teclas/dados.json` para `minhas-animacoes/teclas/dados.json` e troque só o que a pessoa pediu.
2. Tire a folha com seis momentos e mostre para ela:
   `python animacoes/teclas/gravar.py minhas-animacoes/teclas/dados.json minhas-animacoes/teclas/folha.jpg --folha`
3. Olhe a folha você mesmo antes: texto cortado, palavra errada, coisa em cima de coisa. Corrija e tire outra.
4. Só grave o vídeo quando a pessoa disser que pode:
   `python animacoes/teclas/gravar.py minhas-animacoes/teclas/dados.json minhas-animacoes/teclas/teclas.mp4`

Leva de 1 a 5 minutos, conforme o computador.

## O que dá para mudar

Os campos e o valor de cada um, como estão em `animacoes/teclas/modelo.html`:

```js
{letra:'IA',cor:'#ff6a1a',icones:['nuvem','grafico','carta','camera','musica','raio','tesoura','balao','camadas','relogio','lupa','play','estrela','casa','coracao']}
```

Coloque no `dados.json` só os campos que mudam. O que faltar usa o valor acima.

## Regras

- Precisa de `pip install playwright imageio-ffmpeg` e do Chrome ou Edge. Se faltar, diga o que falta e o tamanho, e espere o ok antes de instalar.
- O vídeo sai em 1920x1080, 30 quadros por segundo, sem som.
- Não mude a câmera, a luz nem o tempo, a não ser que a pessoa peça.
- Se ela quiser outro assunto, copie o modelo para a pasta dela e mude a cópia. Não mexa no original.
