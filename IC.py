import math
import numpy as np

def intervalo_confianca(coluna, t=1.960):
    """
    Calcula o intervalo de confiança (95%) para uma série numérica.

    Parâmetros:
        coluna (pandas.Series): Série com os valores numéricos
        t (float): Valor crítico da distribuição t (default = 1.960 para 95%)

    Retorna:
        (IC_menor, IC_maior, media, mediana)
    """
    n = coluna.count()
    media = coluna.mean()
    desvio = coluna.std()

    erro_padrao = desvio / math.sqrt(n)
    ic_menor = media - t * erro_padrao
    ic_maior = media + t * erro_padrao
    mediana = np.median(coluna)

    return ic_menor, ic_maior, media, mediana


def exibir_ic(nome_coluna, coluna, t=1.960):
    """
    Exibe o intervalo de confiança e as medidas centrais formatadas.
    """
    ic_menor, ic_maior, media, mediana = intervalo_confianca(coluna, t)
    print(f"O intervalo da média da coluna {nome_coluna} está entre {ic_menor:.2f} e {ic_maior:.2f}")
    print(f"A média da amostra é {media:.2f} e a mediana é {mediana:.2f}")
    print("-" * 80)
