from calcular_progressao import calcular_progressao
import pandas as pd
from aux_verbas import formatar_moeda

arquivo_entrada = "remuneracao.xlsx"
planilha = pd.read_excel(arquivo_entrada)

resultado = calcular_progressao(planilha)

resumo = {
    "Aumento bruto da folha": resultado["aumento_total_folha"],
    "Diferença de piso antes": resultado["dif_de_piso_antes"],
    "Diferença de piso após": resultado["dif_de_piso_apos"],
    "Redução da diferença de piso": resultado["reducao_dif_de_piso"],
    "Folha antes": resultado["total_folha_antes"],
    "Folha após": resultado["total_folha_apos"],
    "Aumento líquido": resultado["aumento_liquido"]
}
print(resumo)

def gerar_relatorio(resultado):

    relatorio_verbas = pd.DataFrame(
        resultado["relatorio_verbas"]
    )

    resumo = pd.DataFrame({
        "Indicador": [
            "Aumento bruto da folha",
            "Diferença de piso antes",
            "Diferença de piso após",
            "Redução da diferença de piso",
            "Folha antes",
            "Folha após",
            "Aumento líquido"
        ],

        "Valor": [
            resultado["aumento_total_folha"],
            resultado["dif_de_piso_antes"],
            resultado["dif_de_piso_apos"],
            resultado["reducao_dif_de_piso"],
            resultado["total_folha_antes"],
            resultado["total_folha_apos"],
            resultado["aumento_liquido"]
        ]
    })

    with pd.ExcelWriter("relatorio_aumento_folha.xlsx") as writer:

        resumo.to_excel(
            writer,
            sheet_name="Resumo",
            index=False
        )

        relatorio_verbas.to_excel(
            writer,
            sheet_name="Verbas",
            index=False
        )

gerar_relatorio(resultado)