import pyperclip

verbas_para_aumento = [
    1, 24, 35, 36, 80, 82, 90, 108, 109, 425, 910, 1600, 1603, 1606
]

verbas_para_diminuicao = [
    29, 56
]

PROGRESSAO = 0.025

def concatenar_verbas():
    verbas = verbas_para_diminuicao + verbas_para_aumento
    verbas_concatenadas = ";".join(str(n) for n in verbas)
    print("Verbas para copiar: ")
    print(verbas_concatenadas)

    pyperclip.copy(verbas_concatenadas)
    print("Copiado para sua Área de Transferência!")

    return verbas_concatenadas

def gerar_colunas_padrao(lista_de_verbas):
    colunas = [ f"VB{verba:03d}_Valor"
        for verba in lista_de_verbas
    ]

    return colunas

def extrair_numero_verba(coluna):
    return int(coluna.replace("VB", "").replace("_Valor", ""))

def formatar_moeda(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")