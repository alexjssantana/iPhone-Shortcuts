# Atalho do iPhone para baixar vídeos

`baixar.py` roda no app a-Shell, baixa o vídeo com yt-dlp em MP4 (H.264 até 1080p, quando disponível) e abre o atalho `SalvarVideo`, que o salva em Fotos.

## Preparação

1. Instale o **a-Shell** (não o mini) pela App Store.
2. Abra o a-Shell e cole:

   ```
   curl -L https://raw.githubusercontent.com/alexjssantana/iPhone-Shortcuts/main/baixar-videos/instalar.sh -o i.sh && sh i.sh
   ```

   No final deve aparecer "TUDO CERTO". Rode de novo para atualizar.

Depois, monte os dois atalhos abaixo ou, se tiver um Mac, gere os dois prontos (veja o final).

## Atalho 1: `SalvarVideo` (o nome precisa ser exatamente este)

1. **Get File** (a-Shell), arquivo `video.mp4`. Se aparecer a opção de copiar o arquivo (*copy file*), desative: ela pode travar com vídeos grandes.
2. **Salvar no Álbum de Fotos**
3. **Mostrar Notificação**: "Vídeo salvo"

## Atalho 2: `Baixar Vídeo`

1. Nos detalhes, ative **Mostrar na Folha de Compartilhamento** e aceite URLs e Texto. Sem entrada: obter a Área de Transferência.
2. **Obter URLs da Entrada**, com a Entrada do Atalho
3. **Execute Command** (a-Shell), com a opção de abrir o app ativada: `python3 ~/Documents/baixar.py "[URLs]"`

## Conteúdo que exige login

Coloque um `cookies.txt` (formato Netscape) ao lado de `baixar.py`. Ele equivale à sua senha: nunca o compartilhe nem o envie para o repositório.

## Opcional: gerar os atalhos em um Mac

A Apple só assina atalhos em um Mac com o iCloud conectado. No Terminal, dentro desta pasta:

```
python3 gerar_atalhos.py sem-assinatura
mkdir -p assinados
for n in SalvarVideo BaixarVideo; do
  shortcuts sign --mode anyone --input "sem-assinatura/$n.shortcut" --output "assinados/$n.shortcut"
done
```

Envie os dois arquivos de `assinados` para o iPhone por AirDrop e toque em **Adicionar Atalho**. Este caminho ainda não foi testado.
