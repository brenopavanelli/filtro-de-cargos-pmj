from aux_verbas import verbas_para_diminuicao, PROGRESSAO, gerar_colunas_padrao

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
    reducao_dif_de_piso = dif_de_piso_antes - dif_de_piso_apos

    return dif_de_piso_antes, dif_de_piso_apos, reducao_dif_de_piso