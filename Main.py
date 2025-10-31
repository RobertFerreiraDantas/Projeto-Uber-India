from Graficos import *
from IC import *

#importando os dados
dados = pd.read_csv(r"C:\Users\rober\Downloads\ncr_ride_bookings.csv",sep='[,;]',engine='python')


dados.drop(['Cancelled Rides by Customer',
       'Reason for cancelling by Customer', 'Cancelled Rides by Driver',
       'Driver Cancellation Reason', 'Incomplete Rides',
       'Incomplete Rides Reason'],axis=1,inplace=True)

#convertendo rúpia para o real
taxa_inr_brl = 0.061

dados['Booking Value'] = dados['Booking Value'] * taxa_inr_brl

#Fazendo tratamento dos dados
dados['Time'] = (
    pd.to_datetime(dados['Time'], format="%H:%M:%S", errors='coerce')
    .dt.floor('h')
    .dt.time
)

print(dados.isnull().sum()/len(dados)*100)

novo_dados = dados.copy()
colunas = ['Avg VTAT','Avg CTAT','Booking Value','Ride Distance','Driver Ratings','Customer Rating']


novo_dados[colunas] = novo_dados[colunas].fillna(0)
novo_dados['Payment Method'] = novo_dados['Payment Method'].fillna("Não informado")
amostra = novo_dados[(novo_dados[colunas]!=0).all(axis=1)].copy()

#Realizando o intervalo de confiança com IC 95

exibir_ic("Avg VTAT", amostra["Avg VTAT"])
exibir_ic("Avg CTAT", amostra["Avg CTAT"])
exibir_ic("Booking Value", amostra["Booking Value"])
exibir_ic("Ride Distance", amostra["Ride Distance"])
exibir_ic("Driver Ratings", amostra["Driver Ratings"])
exibir_ic("Customer Rating", amostra["Customer Rating"])


#ANALISE

DistanciaCorrida_Normalizada = amostra[['Ride Distance','Payment Method']].copy()
DistanciaCorrida_Normalizada['Ride Distance Normalized'] = pd.cut(DistanciaCorrida_Normalizada['Ride Distance'],
 bins=range(0,60,10))

print(amostra['Payment Method'].value_counts(sort=True))

print(amostra.groupby(['Payment Method'])['Booking Value'].sum().sort_values(ascending=False))

print(DistanciaCorrida_Normalizada.groupby(['Ride Distance Normalized','Payment Method']).count())


print(amostra.groupby(['Time'])['Booking Value'].sum().sort_values(ascending=False))

print(amostra['Time'].value_counts())


localidade_contada_amostra=amostra['Drop Location'].value_counts(sort=True)
localidade_contada=novo_dados['Drop Location'].value_counts(sort=True)

print(localidade_contada.head(10))
print(localidade_contada_amostra.head(10))

por_localidade_amostra = amostra.groupby('Drop Location')['Booking Value'].sum().sort_values(ascending=False)
print(por_localidade_amostra.head(10))


amostra['Date'] = pd.to_datetime(amostra['Date'], format='%d/%m/%Y', errors='coerce')
amostra['Mes'] = amostra['Date'].dt.month
amostra['Dia'] = amostra['Date'].dt.day
soma_por_mes = amostra.groupby('Mes')['Booking Value'].sum().sort_values(ascending=False)
print(soma_por_mes)
soma_por_dia = amostra.groupby('Dia')['Booking Value'].sum().sort_values(ascending=False)
print(soma_por_dia)

print(amostra['Mes'].value_counts())
print(amostra['Dia'].value_counts())


print(amostra.groupby('Vehicle Type')['Booking Value'].sum())
print(amostra.groupby('Vehicle Type')['Ride Distance'].sum())
print(amostra['Vehicle Type'].value_counts())

payment_values = (
    amostra.groupby('Payment Method')['Booking Value']
    .sum()
    .sort_values(ascending=False)
)

#Plotando os gráficos
grafico_lucro_por_pagamento(payment_values)
grafico_top10_horarios(amostra)
grafico_bottom10_horarios(amostra)
grafico_top_localidades(localidade_contada_amostra)
grafico_top_bairros_lucrativos(por_localidade_amostra)
grafico_receita_por_mes(soma_por_mes)
grafico_receita_por_tipo_veiculo(amostra)
grafico_distancia_por_tipo_veiculo(amostra)
grafico_qtd_corridas_por_tipo(amostra)