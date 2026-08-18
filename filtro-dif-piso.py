import pandas as pd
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
    print("Matrículas para copiar: ")
    print(verbas_concatenadas)

    pyperclip.copy(verbas_concatenadas)
    print("Copiado para sua Área de Transferência!")

    return verbas_concatenadas

def filtrar_dif_de_piso(planilha):
    return (
        planilha["VB056_Valor"].fillna(0).ne(0)
        |
        planilha["VB029_Valor"].fillna(0).ne(0)
    )

def totalizar_dif_de_piso(planilha):
    filtro = filtrar_dif_de_piso(planilha)

    valores_vb056 = planilha.loc[filtro, "VB056_Valor"].fillna(0)
    valores_vb029 = planilha.loc[filtro, "VB029_Valor"].fillna(0)

    dif_de_piso = valores_vb056.sum() + valores_vb029.sum()

    return dif_de_piso

def calcular_aumento_sal_padrao(planilha):
    filtro = filtrar_dif_de_piso(planilha)

    valores = planilha.loc[filtro, "VB2010_Valor"].fillna(0)

    aumento_sal_padrao = (valores * PROGRESSAO).sum()

    return aumento_sal_padrao

def calcular_progressao(planilha):
    def formatar_moeda(valor):
        return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

    aumento_total_folha = 0

    relatorio_verbas = []

    for verba in verbas_para_aumento:

        coluna = f"VB{verba:03d}_Valor"

        if coluna not in planilha.columns:
            continue

        total_verba = planilha[coluna].fillna(0).sum()

        aumento_verba = total_verba * PROGRESSAO

        aumento_total_folha += aumento_verba

        verba_pos_progressao = aumento_verba + total_verba

        relatorio_verbas.append({
            "Verba": coluna,
            "Valor Antes": total_verba,
            "Aumento 2,5%": aumento_verba,
            "Valor Após": verba_pos_progressao
        })

        print(f"{coluna} antes avaliada em {formatar_moeda(total_verba)}, teve aumento de {formatar_moeda(aumento_verba)} e foi para {formatar_moeda(verba_pos_progressao)} ")

    dif_de_piso = totalizar_dif_de_piso(planilha)
    aumento_sal_padrao_para_dif_de_piso = calcular_aumento_sal_padrao(planilha)
    diminuicao_dif_de_piso = dif_de_piso - aumento_sal_padrao_para_dif_de_piso

    print(f"O Aumento bruto da folha foi {formatar_moeda(aumento_total_folha)}, incluindo a dif de piso reduzida chegamos a {formatar_moeda(aumento_total_folha+diminuicao_dif_de_piso)}")


    return relatorio_verbas

arquivo_entrada = "remuneracao.xlsx"
planilha = pd.read_excel(arquivo_entrada)

calcular_progressao(planilha)

# Analisar quem possui auxilios pois a 2010 ja totaliza

# Vb 1606 = 1 + 35 + 36
