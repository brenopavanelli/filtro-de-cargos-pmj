import pandas as pd
from aux_verbas import verbas_para_aumento, verbas_para_diminuicao, PROGRESSAO, gerar_colunas_padrao

def filtrar_dif_de_piso(planilha):
    colunas_dif_de_piso = gerar_colunas_padrao(verbas_para_diminuicao)

    filtro = (
        planilha[colunas_dif_de_piso]
        .fillna(0)
        .ne(0)
        .any(axis=1)
    )

    return filtro

def totalizar_dados(planilha):
    filtro = filtrar_dif_de_piso(planilha)

    valores_vb056 = planilha.loc[filtro, "VB056_Valor"].fillna(0)
    valores_vb029 = planilha.loc[filtro, "VB029_Valor"].fillna(0)
    valores_vb2010 = planilha.loc[filtro, "VB2010_Valor"].fillna(0)

    dif_de_piso = valores_vb056.sum() + valores_vb029.sum()
    aumento_sal_padrao = (valores_vb2010 * PROGRESSAO).sum()

    return dif_de_piso, aumento_sal_padrao

def avaliar_dif_de_piso(planilha):
    dif_de_piso_antes, aumento_sal_padrao = totalizar_dados(planilha)
    dif_de_piso_apos = dif_de_piso_antes - aumento_sal_padrao

    return dif_de_piso_antes, dif_de_piso_apos

def calcular_progressao(planilha):
    def formatar_moeda(valor):
        return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

    aumento_total_folha = 0
    total_folha_antes = 0
    total_folha_apos = 0

    relatorio_verbas = []

    for verba in verbas_para_aumento:

        coluna = f"VB{verba:03d}_Valor"

        if coluna not in planilha.columns:
            continue

        total_verba = planilha[coluna].fillna(0).sum()

        aumento_verba = total_verba * PROGRESSAO

        aumento_total_folha += aumento_verba
        total_folha_antes += total_verba

        verba_pos_progressao = aumento_verba + total_verba
        total_folha_apos += verba_pos_progressao

        relatorio_verbas.append({
            "Verba": coluna,
            "Valor Antes": total_verba,
            "Aumento 2,5%": aumento_verba,
            "Valor Após": verba_pos_progressao
        })

        print(f"{coluna} antes avaliada em {formatar_moeda(total_verba)}, teve aumento de {formatar_moeda(aumento_verba)} e foi para {formatar_moeda(verba_pos_progressao)} ")

    dif_de_piso, diminuicao_dif_de_piso = avaliar_dif_de_piso(planilha)

    total_folha_apos += diminuicao_dif_de_piso

    print(f"A Dif de Piso estava em {formatar_moeda(dif_de_piso)} e caiu para {formatar_moeda(diminuicao_dif_de_piso)}")
    print(f"O Aumento bruto da folha foi {formatar_moeda(aumento_total_folha)}")
    print(f"A folha dos servidores do magistério ativos hoje que não receberam sua progressão em 2021 estava em {formatar_moeda(total_folha_antes)} e foi para {formatar_moeda(total_folha_apos)}")
    print(f"{formatar_moeda(total_folha_apos-total_folha_antes)}")
    return relatorio_verbas



arquivo_entrada = "remuneracao.xlsx"
planilha = pd.read_excel(arquivo_entrada)


calcular_progressao(planilha)

