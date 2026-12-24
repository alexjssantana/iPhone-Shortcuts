"""Gera os dois atalhos (ainda sem assinatura). Uso: python3 gerar_atalhos.py PASTA"""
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


def atalho(acoes, glifo, compartilhar):
    return {
        "WFWorkflowActions": acoes,
        "WFWorkflowClientVersion": "2605.0.5",
        "WFWorkflowMinimumClientVersion": 900,
        "WFWorkflowMinimumClientVersionString": "900",
        "WFWorkflowIcon": {
            "WFWorkflowIconStartColor": 4292093695,
            "WFWorkflowIconGlyphNumber": glifo,
        },
        "WFWorkflowHasOutputFallback": False,
        "WFWorkflowHasShortcutInputVariables": compartilhar,
        "WFWorkflowImportQuestions": [],
        "WFWorkflowInputContentItemClasses": ["WFURLContentItem", "WFStringContentItem"],
        "WFWorkflowOutputContentItemClasses": [],
        "WFWorkflowTypes": ["ActionExtension"] if compartilhar else [],
        **({"WFWorkflowNoInputBehavior": {
            "Name": "WFWorkflowNoInputBehaviorGetClipboard", "Parameters": {}}}
           if compartilhar else {}),
    }


LINKS = "6D0B4E0A-52C5-4B8B-9B3F-0C7A3C1F1A01"
LINK = "6D0B4E0A-52C5-4B8B-9B3F-0C7A3C1F1A02"
COMANDO = "6D0B4E0A-52C5-4B8B-9B3F-0C7A3C1F1A03"
ARQUIVO = "6D0B4E0A-52C5-4B8B-9B3F-0C7A3C1F1A04"

BAIXAR = atalho([
    acao("is.workflow.actions.detect.link", UUID=LINKS,
         WFInput=texto(MARCA, {"Type": "ExtensionInput"})),
    acao("is.workflow.actions.getitemfromlist", UUID=LINK,
         WFInput=anexo(saida(LINKS, "URLs"))),
    acao("is.workflow.actions.gettext", UUID=COMANDO,
         WFTextActionText=texto('python3 ~/Documents/baixar.py "%s"' % MARCA,
                                saida(LINK, "Item from List"))),
    acao(A_SHELL + "ExecuteCommandIntent", command=anexo(saida(COMANDO, "Text")),
         openWindow="open", keepGoing=False, ShowWhenRun=False),
], 59693, True)

SALVAR = atalho([
    # copyFile=False: copiar para a memoria trava com videos grandes
    acao(A_SHELL + "GetFileIntent", UUID=ARQUIVO, fileName="video.mp4",
         errorIfNotFound=True, copyFile=False, ShowWhenRun=False),
    acao("is.workflow.actions.savetocameraroll", WFInput=anexo(saida(ARQUIVO, "File"))),
    acao("is.workflow.actions.notification", WFNotificationActionBody="Vídeo salvo em Fotos",
         WFNotificationActionSound=False),
], 59693, False)

if __name__ == "__main__":
    pasta = Path(sys.argv[1])
    pasta.mkdir(parents=True, exist_ok=True)
    for nome, conteudo in {"BaixarVideo": BAIXAR, "SalvarVideo": SALVAR}.items():
        with open(pasta / (nome + ".shortcut"), "wb") as f:
            plistlib.dump(conteudo, f, fmt=plistlib.FMT_BINARY)
