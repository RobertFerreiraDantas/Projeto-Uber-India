import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import pandas as pd


def grafico_lucro_por_pagamento(payment_values):
    payment_series = pd.Series(payment_values)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(payment_series.index, payment_series.values, color='skyblue', edgecolor='black')

    ax.yaxis.set_major_formatter(mticker.StrMethodFormatter('{x:,.0f}'))
    ax.set_ylim(0, payment_series.max() * 1.1)

    for i, value in enumerate(payment_series.values):
        ax.text(i, value / 2, f'{value:,.0f}', ha='center', va='center', fontsize=9, fontweight='bold')

    plt.title('Lucro por Método de Pagamento')
    plt.xlabel('Método de Pagamento')
    plt.ylabel('Lucro (R$)')
    plt.tight_layout()
    plt.show()


def grafico_top10_horarios(amostra):
    valores_por_hora = (
        amostra.groupby('Time')['Booking Value']
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    ax = valores_por_hora.plot(kind='bar', figsize=(10, 5), color='royalblue')
    plt.title('Top 10 horários com maior lucro')
    plt.xlabel('Hora')
    plt.ylabel('Valor total')
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:,.0f}".replace(",", ".")))

    plt.xticks(rotation=45)
    plt.tight_layout()

    for i, v in enumerate(valores_por_hora):
        ax.text(i, v + (v * 0.01), f"{v:,.0f}", ha='center', va='bottom', fontsize=9)

    plt.show()


def grafico_bottom10_horarios(amostra):
    bottom_10 = (
        amostra.groupby('Time')['Booking Value']
        .sum()
        .sort_values(ascending=False)
        .tail(10)
    )

    ax = bottom_10.plot(kind='bar', figsize=(10, 5), color='tomato', edgecolor='black')
    plt.title('Top 10 horários com menor lucro')
    plt.xlabel('Hora')
    plt.ylabel('Lucro (R$)')
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:,.0f}".replace(",", ".")))

    for i, v in enumerate(bottom_10):
        ax.text(i, v + (v * 0.01), f"{v:,.0f}".replace(",", "."), ha='center', va='bottom', fontsize=9)

    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def grafico_top_localidades(localidade_contada_amostra):
    top_10_localidades = localidade_contada_amostra.head(10)
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(top_10_localidades.index, top_10_localidades.values, marker='o', color='royalblue', linewidth=2)

    plt.title('Top 10 Localidades de Destino - Quantidade de Corridas', fontsize=13)
    plt.xlabel('Localidade')
    plt.ylabel('Quantidade de Corridas')
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:,.0f}".replace(",", ".")))

    plt.xticks(rotation=45, ha='right')
    for i, v in enumerate(top_10_localidades.values):
        ax.text(i, v + (v * 0.003), f"{v:,.0f}".replace(",", "."), ha='center', va='bottom', fontsize=9)

    plt.tight_layout()
    plt.show()


def grafico_top_bairros_lucrativos(por_localidade_amostra):
    dados = por_localidade_amostra.head(10)[::-1]
    barras = plt.barh(dados.index, dados.values, color='#3b82f6')

    for barra, valor in zip(barras, dados.values):
        plt.text(
            valor / 2,
            barra.get_y() + barra.get_height() / 2,
            f"R$ {valor:,.0f}".replace(",", "."),
            ha='center', va='center', color='white', fontsize=11, fontweight='bold'
        )

    plt.title('Top 10 Bairros Mais Lucrativos', fontsize=14)
    plt.xlabel('Receita Total (R$)')
    plt.ylabel('Bairro')
    plt.grid(axis='x', linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.show()


def grafico_receita_por_mes(soma_por_mes):
    meses_pt = {
        1: 'Janeiro', 2: 'Fevereiro', 3: 'Março', 4: 'Abril',
        5: 'Maio', 6: 'Junho', 7: 'Julho', 8: 'Agosto',
        9: 'Setembro', 10: 'Outubro', 11: 'Novembro', 12: 'Dezembro'
    }

    soma_por_mes.index = soma_por_mes.index.map(lambda m: meses_pt.get(int(m), str(m)))

    plt.figure(figsize=(10, 6))
    barras_mes = plt.barh(soma_por_mes.index[::-1], soma_por_mes.values[::-1], color='#3b82f6')

    for barra, valor in zip(barras_mes, soma_por_mes.values[::-1]):
        plt.text(
            valor / 2,
            barra.get_y() + barra.get_height() / 2,
            f"R$ {valor:,.0f}".replace(",", "."),
            ha='center', va='center',
            color='white', fontsize=10, fontweight='bold'
        )

    plt.title('Receita por Mês', fontsize=14)
    plt.xlabel('Receita Total (R$)')
    plt.ylabel('Mês')
    plt.grid(axis='x', linestyle='--', alpha=0.5)
    plt.gca().xaxis.set_major_formatter(
        mticker.FuncFormatter(lambda x, _: f"{x:,.0f}".replace(",", "."))
    )
    plt.tight_layout()
    plt.show()


def grafico_receita_por_tipo_veiculo(amostra):
    dados1 = amostra.groupby('Vehicle Type')['Booking Value'].sum().sort_values(ascending=False)
    barras1 = plt.bar(dados1.index, dados1.values, color='#3b82f6')
    for barra, valor in zip(barras1, dados1.values):
        plt.text(barra.get_x() + barra.get_width()/2, valor/2, f"R$ {valor:,.0f}".replace(",", "."),
                 ha='center', va='center', color='white', fontsize=10, fontweight='bold')
    plt.title('Receita por Tipo de Veículo')
    plt.xlabel('Tipo de Veículo')
    plt.ylabel('Receita Total (R$)')
    plt.grid(axis='y', linestyle='--', alpha=0.5)
    plt.gca().yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:,.0f}".replace(",", ".")))
    plt.tight_layout()
    plt.show()


def grafico_distancia_por_tipo_veiculo(amostra):
    dados2 = amostra.groupby('Vehicle Type')['Ride Distance'].sum().sort_values(ascending=False)
    barras2 = plt.bar(dados2.index, dados2.values, color='#10b981')
    for barra, valor in zip(barras2, dados2.values):
        plt.text(barra.get_x() + barra.get_width()/2, valor/2, f"{valor:,.0f}".replace(",", "."),
                 ha='center', va='center', color='white', fontsize=10, fontweight='bold')
    plt.title('Distância Total Percorrida por Tipo de Veículo')
    plt.xlabel('Tipo de Veículo')
    plt.ylabel('Distância Total Percorrida (km)')
    plt.grid(axis='y', linestyle='--', alpha=0.5)
    plt.gca().yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:,.0f}".replace(",", ".")))
    plt.tight_layout()
    plt.show()


def grafico_qtd_corridas_por_tipo(amostra):
    dados3 = amostra['Vehicle Type'].value_counts()
    barras3 = plt.bar(dados3.index, dados3.values, color='#f97316')
    for barra, valor in zip(barras3, dados3.values):
        plt.text(barra.get_x() + barra.get_width()/2, valor/2, f"{valor:,.0f}".replace(",", "."), ha='center',
                 va='center', color='black', fontsize=10, fontweight='bold')
    plt.title('Quantidade de Corridas por Tipo de Veículo')
    plt.xlabel('Tipo de Veículo')
    plt.ylabel('Quantidade de Corridas')
    plt.grid(axis='y', linestyle='--', alpha=0.5)
    plt.gca().yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:,.0f}".replace(",", ".")))
    plt.tight_layout()
    plt.show()
