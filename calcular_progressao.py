import pandas as pd
from aux_verbas import verbas_para_aumento, PROGRESSAO
from filtro_dif_piso import avaliar_dif_de_piso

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

    dif_de_piso_antes, dif_de_piso_apos, reducao_dif_de_piso = avaliar_dif_de_piso(planilha)

    total_folha_antes += dif_de_piso_antes
    total_folha_apos += dif_de_piso_apos

    print(f"O Aumento bruto da folha foi de {formatar_moeda(aumento_total_folha)}")
    print(f"A Dif de Piso estava em {formatar_moeda(dif_de_piso_antes)} e caiu para {formatar_moeda(dif_de_piso_apos)} diminuindo {formatar_moeda(reducao_dif_de_piso)}")
    print(f"A folha dos servidores do magistério ativos hoje que não receberam sua progressão em 2021 estava em {formatar_moeda(total_folha_antes)} e foi para {formatar_moeda(total_folha_apos)}")
    print(f"O Aumento Líquido na folha foi de {formatar_moeda(total_folha_apos-total_folha_antes)}")
    return relatorio_verbas

arquivo_entrada = "remuneracao.xlsx"
planilha = pd.read_excel(arquivo_entrada)

calcular_progressao(planilha)