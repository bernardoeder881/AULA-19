import pandas as pd
import numpy as np

import matplotlib.pyplot as plt

#obtendo os dados
try:
    print('Obtendo os dados ...')
    ENDERECO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    #Tipos de encoding utilizados para testar : iso-8859-1 | latin1 | utf-8 | cp1252
    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep=';', encoding= 'iso-8859-1')

    #DELIMITANDO VARIÁVEIS
    df_roubo_veiculo = df_ocorrencias[['munic', 'roubo_veiculo']]
    
    #agrupando e quantificando as variáveis quantitativa
    df_roubo_veiculo = df_roubo_veiculo.groupby('munic', as_index=False)['roubo_veiculo'].sum()

    #Ordenando em decrescente
    df_roubo_veiculo = df_roubo_veiculo.sort_values(by ='roubo_veiculo', ascending=False)

    print(df_roubo_veiculo)
except Exception as e:
    print(f'Erro ao obter os dados')


    #Obtendo informações
try:
        print(f'Obtendo informações a cerca dos roubos de veículos...')
        array_roubo_veiculo = np.array(df_roubo_veiculo['roubo_veiculo'])
        media_roubo_veiculo = np.mean(array_roubo_veiculo)
        mediana_roubo_veiculo = np.median(array_roubo_veiculo)
        distancia = abs ((media_roubo_veiculo - mediana_roubo_veiculo) / mediana_roubo_veiculo * 100)

        #Obtendo os Quartis
        q1 = np.quantile(array_roubo_veiculo, 0.25)
        q2 = np.quantile(array_roubo_veiculo, 0.50)
        q3 = np.quantile(array_roubo_veiculo, 0.75)
        

        print('\n Medidas Centrais')
        print(40*'=')
        print(f'Média: {media_roubo_veiculo}')
        print(f'Mediana: {mediana_roubo_veiculo}')
        print(f'Distância entre a média e mediana: {distancia}%')
        print(f'Q1: {q1}')
        print(f'Q2: {q2}')
        print(f'Q3: {q3}')


        #menores
        df_roubo_veiculos_menores = df_roubo_veiculo[df_roubo_veiculo ['roubo_veiculo'] < q1]
        #maiores
        df_roubo_veiculos_maiores = df_roubo_veiculo[df_roubo_veiculo ['roubo_veiculo'] > q3]

        print('\n Municipios com Mais Roubos')
        print(40*'=') 
        print( df_roubo_veiculos_maiores)  

        print('\n Municipios com Menos Roubos')
        print(40*'=')
        #ordem crescente 
        print( df_roubo_veiculos_menores.sort_values(by='roubo_veiculo', ascending =True))  
except Exception as e:
        print(f'Erro ao calcular as informações...')

#Medidas de Dispersão - Amplitude total
try:
    # Amplitude Total = maior_valor - menor_valor
    # Quanto mais próximo de zero, maior a homogeneidade dos dados
    # Se for igual a 0, todos os dados são iguais
    # Quanto mais próximo do maior valor, maior a dispersão.
    maximo = np.max(array_roubo_veiculo)
    minimo = np.min(array_roubo_veiculo)
    amplitude = maximo - minimo
    
    print('\n Medidas de Dispersão')
    print(40*'=')
    print(f'Máximo: {maximo}')
    print(f'Mínimo: {minimo}')
    print(f'Amplitude: {amplitude}')

except Exception as e:
      print(f'Erro aco calcular medidas de dispersão {e}')



#Outliers
try:
  
    # IQR (Intervalo Interquartil)
    # É a amplitude dos 50% dos daso mais centrais
    # IQR = q3 -q1
    # Ele ignora os vlores mais extremos, max e min estão fora.
    # Não sofre influência dos extemos.
    # Se for igual a 0, todos os dados são iguais
    # Quanto mais próximo do maior valor, maior a dispersão.

   iqr = q3 - q1
   # limite inferior
   limite_inferior = q1 - (1.5 * iqr)

   # limite superior
   limite_superior = q3 + (1.5 *iqr)
   df_roubo_veiculo_outliers_superiores = df_roubo_veiculo[df_roubo_veiculo['roubo_veiculo'] > limite_superior] 
   df_roubo_veiculo_outliers_inferiores = df_roubo_veiculo[df_roubo_veiculo['roubo_veiculo'] < limite_inferior] 
   print('\n Outliers')
   print(40*'=')
   print(minimo)
   print(f'q1: {q1}')
   print(f'q2: {q2}')
   print(f'q3: {q3}')
   print(f'IQR: {iqr}')
   print(maximo)
   print(40*'=')
   print(f'limite_inferior : {limite_inferior}')
   print(40*'=')
   print(f'limite_superior : {limite_superior}')
   print(40*'=')
   if len(df_roubo_veiculo_outliers_superiores) == 0:
        print('Não exixte outliers superiores')
   else:
        print(df_roubo_veiculo_outliers_superiores)
   print(40*'=')
   if len(df_roubo_veiculo_outliers_inferiores) == 0:
        print('Não exixte outliers inferiores')
   else: 
     print(df_roubo_veiculo_outliers_inferiores)

 
except Exception as e:
      print(f'Erro aco calcular Outliers {e}')

#Visualizando os dados
try:
     # mostarando cidades com maiores roubos
     #plt.figure(figsize=(10,5))
     plt.subplots(2,1, figsize=(16,8))

     #1
     plt.subplot(2,1,1)
     df_roubo_veiculos_maiores = df_roubo_veiculos_maiores.sort_values(by='roubo_veiculo', ascending = True )
     plt.barh(df_roubo_veiculos_maiores['munic'].head(10),df_roubo_veiculos_maiores['roubo_veiculo'].head(10))
     plt.title('Cidades com maiores casos de roubos')

     #2
     plt.subplot(2,1,2)
     df_roubo_veiculos_menores = df_roubo_veiculos_menores.sort_values(by='roubo_veiculo', ascending = True )
     plt.barh(df_roubo_veiculos_menores['munic'].head(10),df_roubo_veiculos_menores['roubo_veiculo'].head(10))
     plt.title('Cidades com menores casos de roubos')
     plt.show()
except Exception as e:
    print(f'erro ao plotar gráfico: {e}')      