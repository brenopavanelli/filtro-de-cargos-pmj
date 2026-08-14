import pandas as pd
import pyperclip

def filtrar_padrao_admissao(planilha):
    return planilha[planilha["Padrão Admissão"].isin([3, 11])]

def filtrar_cargos(planilha):
    termos = [
        "PROF",
        "DIRETOR DE ESCOLA",
        "ENSINO",
        "COORDENADOR",
        "EDUCACIONAL",
        "EDUCACAO"
    ]

    filtro_cargo = planilha["Descrição Cargo"].str.contains(
        "|".join(termos),
        case=False,
        na=False
    )

    filtro_cargo_origem = planilha["Descrição Cargo Origem"].str.contains(
        "|".join(termos),
        case=False,
        na=False
    )

    return planilha[filtro_cargo | filtro_cargo_origem]

def contabilizar_servidores(planilha):
    def contabilizar_rescindidos(planilha):
        total = (planilha["Situação"] == "Rescindido").sum()

        return total

    def contabilizar_ativos(planilha):
        total = len(planilha) - contabilizar_rescindidos(planilha)

        return total

    return {
        "rescindidos": contabilizar_rescindidos(planilha),
        "ativos": contabilizar_ativos(planilha)
    }

def concatenar_matriculas(planilha):
    matriculas= planilha.loc[
        planilha["Situação"] != "Rescindido", "Matrícula"
    ]
    matriculas_concatenadas = ";".join(matriculas.astype(str))
    print("Matrículas para copiar: ")
    print(matriculas_concatenadas)

    pyperclip.copy(matriculas_concatenadas)
    print("Copiado para sua Área de Transferência!")

    return matriculas_concatenadas

def filtrar_ativos_2021():
    arquivo_entrada = "servidores.xlsx"
    arquivo_saida = "servidores_educacao.xlsx"

    planilha = pd.read_excel(arquivo_entrada)

    planilha = filtrar_padrao_admissao(planilha)
    planilha = filtrar_cargos(planilha)

    # planilha.to_excel(arquivo_saida, index=False)

    print(f"{len(planilha)} registros encontrados.")
    print(f"Total de servidores ativos: {contabilizar_servidores(planilha)["ativos"]}")
    print(f"Total de servidores rescindidos: {contabilizar_servidores(planilha)["rescindidos"]}")

    concatenar_matriculas(planilha)


filtrar_ativos_2021()

# concatenar matriculas encontradas com ;
# analítica e pegar o total
# separar professor de creche para avaliar diferença de piso, pois aumentar o salario deles diminuiu o vlaor do piso apenas e nao resulta em aumento de custo para a folha