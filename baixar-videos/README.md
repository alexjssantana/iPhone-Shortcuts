# Atalho do iPhone para baixar vídeos

`baixar.py` roda no app a-Shell, baixa o vídeo com yt-dlp em MP4 (H.264 até 1080p, quando disponível) e reabre o atalho, que o salva em Fotos.

## Preparação

1. Instale o **a-Shell** (não o mini) pela App Store.
2. Abra o a-Shell e cole:

   ```
   curl -L https://raw.githubusercontent.com/alexjssantana/iPhone-Shortcuts/main/baixar-videos/instalar.sh -o i.sh && sh i.sh
   ```

   No final deve aparecer "TUDO CERTO". Rode de novo para atualizar.
3. O Safari abre e baixa o [BaixarVideo.shortcut](https://raw.githubusercontent.com/alexjssantana/iPhone-Shortcuts/main/baixar-videos/BaixarVideo.shortcut). Toque no arquivo baixado e em **Adicionar Atalho**. Não mude o nome `BaixarVideo`.

## Como o atalho funciona (ou como montar à mão)

O nome precisa ser exatamente `BaixarVideo`.

Nos detalhes, ative **Mostrar na Folha de Compartilhamento** e aceite URLs e Texto. Sem entrada: obter a Área de Transferência.

1. **Obter URLs da Entrada**, com a Entrada do Atalho
2. **Obter Item da Lista**: primeiro item de URLs
3. **Se** Item da Lista **tem algum valor**
   - **Execute Command** (a-Shell), abrindo o app: `python3 ~/Documents/baixar.py "[Item da Lista]"`
4. **Senão**
   - **Get File** (a-Shell): `video.mp4`, com a opção *as a copy* **ativada** (sem ela, [falha no iOS 27.2](https://github.com/holzschu/a-shell/issues/1138); com ela, vídeos perto de 2 GB podem não salvar)
   - **Salvar no Álbum de Fotos**
5. **Fim do Se**

O atalho não espera o a-Shell terminar. Por isso o `baixar.py` o reabre sem link no fim do download, e ele cai no "Senão", que salva o vídeo.

## Conteúdo que exige login

Coloque um `cookies.txt` (formato Netscape) ao lado de `baixar.py`. Ele equivale à sua senha: nunca o compartilhe nem o envie para o repositório.

## Alterar o atalho

Edite `gerar_atalho.py` e rode `python3 gerar_atalho.py`, em qualquer computador. Ele recria o `BaixarVideo.shortcut` já assinado pelo [Shortcuty](https://sign.shortcuty.app/), um serviço gratuito de terceiros que recebe uma cópia do atalho. Não coloque senhas nele.
