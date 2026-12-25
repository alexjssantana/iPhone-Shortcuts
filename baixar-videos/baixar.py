"""Baixa um video com yt-dlp no a-Shell (iPhone) e reabre o atalho para salvar em Fotos.

Uso: python3 baixar.py "LINK"
"""
import glob
import os
import re
import sys

import yt_dlp
from yt_dlp.utils import DownloadError, MaxDownloadsReached

# Sem link na entrada, o atalho BaixarVideo salva em Fotos o video ja baixado
ATALHO_SALVAR = "shortcuts://run-shortcut?name=BaixarVideo&input=text&text=salvar"
DOCUMENTOS = os.path.dirname(os.path.abspath(__file__))
# Pasta que as acoes do a-Shell no app Atalhos usam por padrao
DESTINO = os.environ.get("SHORTCUTS") or DOCUMENTOS
FINAL = os.path.join(DESTINO, "video.mp4")


def main():
    if sys.argv[1:] == ["--checar"]:
        print("yt-dlp", yt_dlp.version.__version__)
        return 0

    achado = re.search(r"https?://\S+", " ".join(sys.argv[1:]))
    if not achado:
        print("ERRO: nenhum link recebido.")
        return 1

    # Remove o video anterior, para nunca salvar o arquivo errado
    for antigo in glob.glob(os.path.join(glob.escape(DESTINO), "video.*")):
        os.remove(antigo)

    opcoes = {
        "outtmpl": os.path.join(DESTINO.replace("%", "%%"), "video.%(ext)s"),
        # O app Fotos so aceita H.264/HEVC com AAC em mp4
        "format": (
            "bv*[vcodec~='^(avc|h264)']+ba[acodec^=mp4a]"
            "/b[vcodec~='^(avc|h264)']"
            "/bv*[vcodec~='^(hvc|hev|h265)']+ba[acodec^=mp4a]"
            "/b[ext=mp4]/bv*+ba/b"
        ),
        "format_sort": ["res:1080"],
        "merge_output_format": "mp4",
        "postprocessors": [{"key": "FFmpegVideoRemuxer", "preferedformat": "mp4"}],
        "noplaylist": True,
        "max_downloads": 1,  # em carrossel, fica com o primeiro video
        "ignoreerrors": True,
        "updatetime": False,
    }
    cookies = os.path.join(DOCUMENTOS, "cookies.txt")
    if os.path.exists(cookies):
        opcoes["cookiefile"] = cookies

    try:
        with yt_dlp.YoutubeDL(opcoes) as ydl:
            ydl.download([achado.group(0)])
    except (MaxDownloadsReached, DownloadError):
        pass  # o que vale e o arquivo final existir

    # Sites que bloqueiam o download as vezes devolvem um arquivo de poucos bytes
    if not os.path.exists(FINAL) or os.path.getsize(FINAL) < 10_000:
        print("\nNAO BAIXOU. Veja a mensagem de erro acima.")
        return 1

    print("\nPronto! Salvando em Fotos...")
    os.system('open "%s"' % ATALHO_SALVAR)
    return 0


if __name__ == "__main__":
    sys.exit(main())
