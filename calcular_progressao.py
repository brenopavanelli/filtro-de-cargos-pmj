import pandas as pd
from aux_verbas import verbas_para_aumento, PROGRESSAO, extrair_numero_verba
from filtro_dif_piso import avaliar_dif_de_piso

def calcular_progressao(planilha):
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
            "Verba": extrair_numero_verba(coluna),
            "Valor Antes": total_verba,
            "Aumento 2,5%": aumento_verba,
            "Valor Após": verba_pos_progressao
        })

    dif_de_piso_antes, dif_de_piso_apos, reducao_dif_de_piso = avaliar_dif_de_piso(planilha)

    total_folha_antes += dif_de_piso_antes
    total_folha_apos += dif_de_piso_apos
    aumento_liquido = total_folha_apos-total_folha_antes

    return {
        "aumento_total_folha": float(aumento_total_folha),
        "dif_de_piso_antes": float(dif_de_piso_antes),
        "dif_de_piso_apos": float(dif_de_piso_apos),
        "reducao_dif_de_piso": float(reducao_dif_de_piso),
        "total_folha_antes": float(total_folha_antes),
        "total_folha_apos": float(total_folha_apos),
        "aumento_liquido": float(aumento_liquido),
        "relatorio_verbas": relatorio_verbas
    }

arquivo_entrada = "remuneracao.xlsx"
planilha = pd.read_excel(arquivo_entrada)

calcular_progressao(planilha)