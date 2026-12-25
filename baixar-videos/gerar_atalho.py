"""Gera o atalho BaixarVideo (ainda sem assinatura). Uso: python3 gerar_atalho.py PASTA

Com link na entrada, manda o a-Shell baixar. Sem link (quando o baixar.py reabre
o atalho no fim do download), salva o video em Fotos.
"""
import plistlib
import sys
from pathlib import Path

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
    # copyFile=False: copiar para a memoria trava com videos grandes
    acao(A_SHELL + "GetFileIntent", UUID=ARQUIVO, fileName="video.mp4",
         errorIfNotFound=True, copyFile=False, ShowWhenRun=False),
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

if __name__ == "__main__":
    pasta = Path(sys.argv[1])
    pasta.mkdir(parents=True, exist_ok=True)
    with open(pasta / "BaixarVideo.shortcut", "wb") as f:
        plistlib.dump(ATALHO, f, fmt=plistlib.FMT_BINARY)
