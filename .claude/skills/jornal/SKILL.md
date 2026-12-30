---
name: jornal
description: Jornal com marca-texto. Manchete em papel rasgado, com o marca-texto passando na frase. Use quando a pessoa escrever /jornal ou pedir uma animação desse estilo.
---

# Jornal com marca-texto

Manchete em papel rasgado, com o marca-texto passando na frase.

## Como fazer

1. Copie `animacoes/jornal/dados.json` para `minhas-animacoes/jornal/dados.json` e troque só o que a pessoa pediu.
2. Tire a folha com seis momentos e mostre para ela:
   `python animacoes/jornal/gravar.py minhas-animacoes/jornal/dados.json minhas-animacoes/jornal/folha.jpg --folha`
3. Olhe a folha você mesmo antes: texto cortado, palavra errada, coisa em cima de coisa. Corrija e tire outra.
4. Só grave o vídeo quando a pessoa disser que pode:
   `python animacoes/jornal/gravar.py minhas-animacoes/jornal/dados.json minhas-animacoes/jornal/jornal.mp4`

Leva de 1 a 5 minutos, conforme o computador.

## O que dá para mudar

Os campos e o valor de cada um, como estão em `animacoes/jornal/modelo.html`:

```js
{jornal:'O Canal',manchete:['Canal pequeno já faz animação','de documentário em casa'],destaque:'sem abrir o After Effects',data:'29 DE DEZEMBRO DE 2026',cor:'#ffd23f',texto1:'A técnica troca o gerador de vídeo por código. O programa desenha cada camada, calcula a sombra e grava quadro por quadro.',texto2:'Quem pede continua no comando: muda o texto, a cor e o tempo sem perder o resto da cena que já estava boa.'}
```

`destaque` é uma linha própria, abaixo da `manchete`, e é nela que passa o marca-texto: não repita a frase nas duas. Troque também `data`, `texto1` e `texto2` pelo assunto da pessoa.

Coloque no `dados.json` só os campos que mudam. O que faltar usa o valor acima.

## Regras

- Precisa de `pip install playwright imageio-ffmpeg` e do Chrome ou Edge. Se faltar, diga o que falta e o tamanho, e espere o ok antes de instalar.
- O vídeo sai em 1920x1080, 30 quadros por segundo, sem som.
- Não mude a câmera, a luz nem o tempo, a não ser que a pessoa peça.
- Se ela quiser outro assunto, copie o modelo para a pasta dela e mude a cópia. Não mexa no original.
