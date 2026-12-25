# Instala o yt-dlp e o baixar.py no a-Shell (app completo, nao o mini).
BASE=https://raw.githubusercontent.com/alexjssantana/iPhone-Shortcuts/main/baixar-videos

echo "1/3 Instalando o yt-dlp (pode levar alguns minutos)..."
pip install -U "yt-dlp[curl-cffi]" || pip install --no-deps -U yt-dlp

echo "2/3 Baixando o script..."
curl -fsSL "$BASE/baixar.py" -o "$HOME/Documents/baixar.py"

echo "3/3 Conferindo..."
if python3 "$HOME/Documents/baixar.py" --checar; then
  echo "TUDO CERTO. Abrindo o atalho: baixe o arquivo, toque nele e em Adicionar Atalho."
  open "$BASE/BaixarVideo.shortcut"
else
  echo "ALGO FALHOU. Veja as mensagens acima."
fi
