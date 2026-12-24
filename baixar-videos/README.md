# Atalho do iPhone para baixar vídeos

`baixar.py` roda no app a-Shell, baixa o vídeo com yt-dlp em MP4 (H.264 até 1080p, quando disponível) e abre o atalho `SalvarVideo`, que o salva em Fotos.

## Preparação

1. Instale o **a-Shell** (não o mini) pela App Store.
2. No a-Shell: `pip install -U "yt-dlp[curl-cffi]"`. Se falhar: `pip install --no-deps -U yt-dlp`.
3. Copie `baixar.py` para a pasta do a-Shell no app Arquivos.

## Atalho 1: `SalvarVideo` (o nome precisa ser exatamente este)

1. **Get File** (a-Shell), arquivo `video.mp4`
2. **Salvar no Álbum de Fotos**
3. **Mostrar Notificação**: "Vídeo salvo"

## Atalho 2: `Baixar Vídeo`

1. Nos detalhes, ative **Mostrar na Folha de Compartilhamento** e aceite URLs e Texto. Sem entrada: obter a Área de Transferência.
2. **Obter URLs da Entrada**, com a Entrada do Atalho
3. **Execute Command** (a-Shell), com a opção de abrir o app ativada: `python3 ~/Documents/baixar.py "[URLs]"`

## Conteúdo que exige login

Coloque um `cookies.txt` (formato Netscape) ao lado de `baixar.py`. Ele equivale à sua senha: nunca o compartilhe nem o envie para o repositório.
