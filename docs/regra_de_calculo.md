# Regras de cálculo

## 1. Progressão

Percentual utilizado:

PROGRESSAO = 2,5%

Valor do aumento:

Aumento = Valor da verba × 0,025

O aumento é calculado para as seguintes verbas, que fora extraídas da folha analítica dos servidores que atendem ao filtro:

- 001
- 024
- 035
- 036
- 080
- 082
- 090
- 108
- 109
- 425
- 910
- 1600
- 1603
- 1606

As verbas são armazenadas no arquivo `aux_verbas.py`.

---

## 2. Diferença de piso

São consideradas as verbas:

- 029
- 056

O servidor entra no cálculo quando possui valor diferente de zero
em pelo menos uma dessas verbas.

Essa verba diminiu conforme a remuneração base do servidor aumenta.

---

## 3. Cálculo da diferença de piso

Totaliza as verbas 29 e 56

---

## 4. Redução da diferença de piso

A redução é calculada por:

Diferença antes - Diferença após (com base no aumento do salário temos o quanto diminui a dif. de piso)

---

## 5. Impacto na folha

Folha antes + Aumento de 2,5% em cada verba - Redução na Dif. de Piso

