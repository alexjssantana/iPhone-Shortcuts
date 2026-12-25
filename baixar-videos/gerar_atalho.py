"""Gera e assina o atalho BaixarVideo. Uso: python3 gerar_atalho.py

O iOS so importa atalhos assinados pela Apple. A assinatura e feita pelo servico
gratuito Shortcuty, que recebe uma copia do atalho: nao coloque senhas nele.

Com link na entrada, manda o a-Shell baixar. Sem link (quando o baixar.py reabre
o atalho no fim do download), salva o video em Fotos.
"""
import json
import plistlib
import subprocess
from pathlib import Path

NOME = "BaixarVideo"
ASSINADOR = "https://sign.shortcuty.app/sign"

A_SHELL = "AsheKube.app.a-Shell."
MARCA = "\ufffc"  # posicao da variavel dentro do texto


def saida(uuid, nome):
    return {"Type": "ActionOutput", "OutputUUID": uuid, "OutputName": nome}


def anexo(valor):
    return {"Value": valor, "WFSerializationType": "WFTextTokenAttachment"}


def texto(modelo, valor):
    return {
        "Value": {
            "string": modelo,
            "attachmentsByRange": {"{%d, 1}" % modelo.index(MARCA): valor},
        },
        "WFSerializationType": "WFTextTokenString",
    }


def acao(ident, **parametros):
    return {"WFWorkflowActionIdentifier": ident, "WFWorkflowActionParameters": parametros}


LINKS = "6D0B4E0A-52C5-4B8B-9B3F-0C7A3C1F1A01"
LINK = "6D0B4E0A-52C5-4B8B-9B3F-0C7A3C1F1A02"
COMANDO = "6D0B4E0A-52C5-4B8B-9B3F-0C7A3C1F1A03"
ARQUIVO = "6D0B4E0A-52C5-4B8B-9B3F-0C7A3C1F1A04"
SE = "6D0B4E0A-52C5-4B8B-9B3F-0C7A3C1F1A05"

ACOES = [
    acao("is.workflow.actions.detect.link", UUID=LINKS,
         WFInput=texto(MARCA, {"Type": "ExtensionInput"})),
    acao("is.workflow.actions.getitemfromlist", UUID=LINK,
         WFInput=anexo(saida(LINKS, "URLs"))),
    # Se o link tem algum valor (condicao 100)
    acao("is.workflow.actions.conditional", GroupingIdentifier=SE, WFControlFlowMode=0,
         WFCondition=100,
         WFInput={"Type": "Variable", "Variable": anexo(saida(LINK, "Item from List"))}),
    acao("is.workflow.actions.gettext", UUID=COMANDO,
         WFTextActionText=texto('python3 ~/Documents/baixar.py "%s"' % MARCA,
                                saida(LINK, "Item from List"))),
    acao(A_SHELL + "ExecuteCommandIntent", command=anexo(saida(COMANDO, "Text")),
         openWindow="open", keepGoing=False, ShowWhenRun=False),
    # Senao
    acao("is.workflow.actions.conditional", GroupingIdentifier=SE, WFControlFlowMode=1),
    # copyFile=True: sem a copia, o Get File falha no iOS 27.2 (holzschu/a-shell#1138).
    # Em troca, videos muito grandes (relato com 2 GB) podem estourar o tempo.
    acao(A_SHELL + "GetFileIntent", UUID=ARQUIVO, fileName="video.mp4",
         errorIfNotFound=True, copyFile=True, ShowWhenRun=False),
    acao("is.workflow.actions.savetocameraroll", WFInput=anexo(saida(ARQUIVO, "File"))),
    acao("is.workflow.actions.conditional", GroupingIdentifier=SE, WFControlFlowMode=2),
]

ATALHO = {
    "WFWorkflowActions": ACOES,
    "WFWorkflowClientVersion": "2605.0.5",
    "WFWorkflowMinimumClientVersion": 900,
    "WFWorkflowMinimumClientVersionString": "900",
    "WFWorkflowIcon": {
        "WFWorkflowIconStartColor": 4292093695,
        "WFWorkflowIconGlyphNumber": 59693,
    },
    "WFWorkflowHasOutputFallback": False,
    "WFWorkflowHasShortcutInputVariables": True,
    "WFWorkflowImportQuestions": [],
    "WFWorkflowInputContentItemClasses": ["WFURLContentItem", "WFStringContentItem"],
    "WFWorkflowOutputContentItemClasses": [],
    "WFWorkflowTypes": ["ActionExtension"],
    "WFWorkflowNoInputBehavior": {
        "Name": "WFWorkflowNoInputBehaviorGetClipboard", "Parameters": {}},
}


def assinar(conteudo):
    corpo = json.dumps({"shortcutName": NOME, "shortcut": plistlib.dumps(conteudo).decode()})
    # O servico recusa o urllib do Python, mas aceita o curl
    assinado = subprocess.run(
        ["curl", "-fsS", "-m", "120", "-H", "Content-Type: application/json",
         "--data-binary", "@-", ASSINADOR],
        input=corpo.encode(), stdout=subprocess.PIPE, check=True).stdout
    if not assinado.startswith(b"AEA1"):
        raise SystemExit("O servico nao devolveu um atalho assinado.")
    return assinado


if __name__ == "__main__":
    destino = Path(__file__).with_name(NOME + ".shortcut")
    destino.write_bytes(assinar(ATALHO))
    print("Criado:", destino)
