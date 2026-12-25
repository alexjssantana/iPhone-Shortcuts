# Atalho do iPhone para baixar vídeos

`baixar.py` roda no app a-Shell, baixa o vídeo com yt-dlp em MP4 (H.264 até 1080p, quando disponível) e reabre o atalho, que o salva em Fotos.

## Preparação

1. Instale o **a-Shell** (não o mini) pela App Store.
2. Abra o a-Shell e cole:

   ```
   curl -L https://raw.githubusercontent.com/alexjssantana/iPhone-Shortcuts/main/baixar-videos/instalar.sh -o i.sh && sh i.sh
   ```

   No final deve aparecer "TUDO CERTO". Rode de novo para atualizar.

Depois, monte o atalho abaixo ou, se tiver um Mac, gere-o pronto (veja o final).

## O atalho: `BaixarVideo` (o nome precisa ser exatamente este)

Nos detalhes, ative **Mostrar na Folha de Compartilhamento** e aceite URLs e Texto. Sem entrada: obter a Área de Transferência.

1. **Obter URLs da Entrada**, com a Entrada do Atalho
2. **Obter Item da Lista**: primeiro item de URLs
3. **Se** Item da Lista **tem algum valor**
   - **Execute Command** (a-Shell), abrindo o app: `python3 ~/Documents/baixar.py "[Item da Lista]"`
4. **Senão**
   - **Get File** (a-Shell): `video.mp4`, com a cópia do arquivo (*copy file*) desativada
   - **Salvar no Álbum de Fotos**
5. **Fim do Se**

O atalho não espera o a-Shell terminar. Por isso o `baixar.py` o reabre sem link no fim do download, e ele cai no "Senão", que salva o vídeo.

## Conteúdo que exige login

Coloque um `cookies.txt` (formato Netscape) ao lado de `baixar.py`. Ele equivale à sua senha: nunca o compartilhe nem o envie para o repositório.

## Opcional: gerar o atalho em um Mac

A Apple só assina atalhos em um Mac com o iCloud conectado. No Terminal, dentro desta pasta:

```
python3 gerar_atalho.py sem-assinatura
mkdir -p assinados
shortcuts sign --mode anyone --input sem-assinatura/BaixarVideo.shortcut --output assinados/BaixarVideo.shortcut
```

Envie o arquivo de `assinados` para o iPhone por AirDrop e toque em **Adicionar Atalho**. Este caminho ainda não foi testado.
