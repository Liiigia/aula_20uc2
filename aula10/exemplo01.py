import pandas as pd  
import numpy as np  
import matplotlib.pyplot as plt 




# Conextando os dados
try:
    print('Obtendo dados...')

    ENDERECO_DADOS =   'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    # 'utf-8', 'iso-8859-1', latin, cp1252
    df_ocorrencias = pd.read_csv(ENDERECO_DADOS,  sep=';',encoding='iso-8859-1')
   
    # Delimitando as variáveis
    df_roubo_veiculo = df_ocorrencias[['munic', 'roubo_veiculo']]
    
    # Agrupando e quantificando por município
    df_roubo_veiculo = df_roubo_veiculo.groupby('munic', as_index=False)['roubo_veiculo'].sum()   # reset_index() é para a informação, nete caso munic ficar na coluna correta
    
    print(df_roubo_veiculo.head())

except Exception as e:
    print(f'Erro ao obter dados {e}')


# Obter informações do padrão de roubos de veículos
try:
    print('Obtendo informações do padrão de roubos de veículos')

    array_roubo_veiculo = np.array(df_roubo_veiculo['roubo_veiculo'])

    # medidas de tendência central

    media = np.mean(array_roubo_veiculo)
    meidana = np.median(array_roubo_veiculo)
    distancia_media_mediana = ((media - meidana) / meidana) * 100    # multipla or 100 para obter o resultado final em %
   
# Printando de tendencia central
    print('\nMedidas de tendência central')
    print(30*'=')
    print(f'\nMedia: {media:.3f}')
    print(f'Mediana: {meidana:.3f}')
    print(f'distancia_media_mediana: {distancia_media_mediana:.3f}')


except Exception as e:
    print(f'Erro ao obter informações...{e}')


# Obtendo medidas estatísticas    
try:

    q1 = np.quantile(array_roubo_veiculo, .25)
    q2 = np.quantile(array_roubo_veiculo, .50)
    q3 = np.quantile(array_roubo_veiculo, .75)

    print('\nMedidas de Posição')
    print(30*'=')
    print(f'Q1: {q1}')
    print(f'Q2: {q2}')
    print(f'Q3: {q3}')  

    # menores
    df_roubo_veiculo_menores = df_roubo_veiculo[df_roubo_veiculo['roubo_veiculo'] < q1]

    # maiores
    df_roubo_veiculo_maiores = df_roubo_veiculo[df_roubo_veiculo['roubo_veiculo'] > q3]


    print('\nMenores')
    print(30*'=')
    print(df_roubo_veiculo_menores.sort_values(by='roubo_veiculo'))

    print('\nMaiores')
    print(30*'=')
    print(df_roubo_veiculo_maiores.sort_values(by='roubo_veiculo', ascending=False))     #ascending filtra ordem decrescente, se eu quiser mostrar os 5 primeiros, coloque .head()

# except Exception as e:
#     print(f'Erro ao obter medidas estatisticas {e}')


    # Medidas de Dispersão
    maximo = np.max(array_roubo_veiculo)
    minimo = np.min(array_roubo_veiculo)
    amplitude_total = maximo - minimo

    print('\nPrintando Medidas de Dispersão:')
    print(f'Máximo: {maximo}')
    print(f'Mínimo: {minimo}')
    print(f'Amplitude_Total: {amplitude_total}')
   

    # Intervalo interquartil
    iqr = q3 - q1            # iqr, conjunto de dados mais centrais 

  
   # Limite Inferior
    limite_inferior = q1 - (1.5 * iqr)

   # Limite Superior
    limite_superior = q3 + (1.5 * iqr)
    print()
    print(f'\nIQR: {iqr}')
    print(f'\nLimite_inferior: {limite_inferior}')
    print(f'\nLimite_superior: {limite_superior}')


    # Outliers Inferiores:
    df_roubo_veiculo_outliers_inferiores = df_roubo_veiculo[df_roubo_veiculo['roubo_veiculo'] < limite_inferior]

    # Outliers Superiores:
    df_roubo_veiculo_outliers_superiores = df_roubo_veiculo[df_roubo_veiculo['roubo_veiculo'] > limite_superior]


    print('\nOutlieres Inferiores')
    if len(df_roubo_veiculo_outliers_inferiores) == 0: 
        print('Não há outliers inferiores')
    else:
         print(df_roubo_veiculo_outliers_superiores.sort_values(by='roubo_veiculo', ascending=True))

    print('\nOutlieres Superiores')
    if len(df_roubo_veiculo_outliers_superiores) == 0: 
        print('Não há outliers superiores')
    else:
        print(df_roubo_veiculo_outliers_superiores.sort_values(by='roubo_veiculo', ascending=False))
    

except Exception as e:
    print(f'Erro ao plotar o gráficos {e}')



# Medidas de Dispersão
try:
    print('Obtendo medidas de dispersão...')
    # Variância: Observat a dispersão dos dados
    # Observar-se em relação a média
    # é a média dos quadrados das diferenças entre cada valor e a média
    # O resultado da variância está elevado ao quadrado

    # variância
    viariancia = np.var(array_roubo_veiculo)

    # Distância entre variância e a média             # a variãncia é em relaçao a media
    distancia_variancia_media = viariancia / (media ** 2) * 100            # ** eleva ao quadrado, ao cubo

    # Desvio Padrão             # ver o afastamento 
    # Observa-se também em relação a média                    # desvio padrão é raiz quadrada da variânica, observa-se tbm a média
    # O desvio padrão é a Raiz Quadrada da variância
    # Apresenta os dado. O quanto cada valor está se afastndo da média, tanto para mais ou para menos
    desvio_padrao = np.std(array_roubo_veiculo)


    # Coeficiente de Variação
    # É a magnitude  do desvio padrão em relação a média
    coef_variacao = desvio_padrao / media * 100
    

    print(f'Variância: {viariancia}')
    print(f'Distânica variância p/Média: {distancia_variancia_media}')
    print(f'Desvio padrão: {desvio_padrao}')
    print(f'Coeficiente de Variação: {coef_variacao}')
    


except Exception as e:   
    print(f'Erro ao calcular medidas de dispersão: {e}') 


# Medida de destribuição
try:
        print('Calculando medidas de distribuição...')
        # Assimetria
        # Descreve se a distribuição é simétrica ou assimétrica
        # Indica como os dados estão disribuídos em torno do centro
        # Concentração em qual lado?

        # Ponto de Observação:
        # -0.5 a 0.5 => Mais simétrica
        # Entre 0.5 e 1 => Assimetria Mpderada
        # Acima de 1 => Assimetria Alta
        assimetria = df_roubo_veiculo['roubo_veiculo'].skew()       #skew = assimetria

        print(F'Assimetria: {assimetria:.2f}')

        # Curtose
        curtose = df_roubo_veiculo['roubo_veiculo'].kurtosis()
        print(F'Curtose: {curtose}')

except Exception as e: 
     print(f'Erro ao calcular medidas de distribuição: {e}') 

    
       



# Visualizando os Dados
try:
    print('Visualizando os Dados')

    plt.subplots(2, 2, figsize=(16, 7))


 # Posição 1
    # Sem outliers
    plt.subplot(2, 2, 1)
    plt.boxplot(array_roubo_veiculo, vert=False, showmeans=True)


    # Posição 2
    # Sem outliers
    plt.subplot(2, 2, 2)
    plt.hist(array_roubo_veiculo, bins=198, edgecolor='black')
    
    plt.title('Frequência dos roubos')


    # Posição 03
    plt.subplot(2, 2, 3)
    plt.text(0.1, 0.9, f'Média: {media:.2f}', fontsize=12)
    plt.text(0.1, 0.8, f'Mediana: {meidana:.2f}', fontsize=12)
    plt.text(0.1, 0.7, f'Distância: {distancia_media_mediana:.2f}', fontsize=12)
    plt.text(0.1, 0.6, f'Menor Valor: {minimo:.2f}', fontsize=12)
    plt.text(0.1, 0.5, f'Limite Inferior: {limite_inferior:.2f}', fontsize=12)                 # O 0.9, 0.8 etc são as distancias de um para outro, poderia ser o.85 ao invez de 0.80
    plt.text(0.1, 0.4, f'Q1: {q1}', fontsize=12) 
    plt.text(0.1, 0.3, f'Q3: {q3}', fontsize=12) 
    plt.text(0.1, 0.2, f'Limite Superior: {limite_superior:.2f}', fontsize=12)  
    plt.text(0.1, 0.1, f'Máximo: {maximo:.2f}', fontsize=12)  

    plt.text(0.6, 0.9, f'Amplitude: {amplitude_total:.2f}', fontsize=12)  
    plt.text(0.6, 0.8, f'IQR: {iqr:.2f}', fontsize=12)  

    # # Posição 04
    # # Gráfico de Barras
    # # Ranking dos outliers superiores
    plt.subplot(2, 2, 4)
    # # Ordenando
    # df_roubo_veiculo_outliers_superiores_ordenados = df_roubo_veiculo_outliers_superiores.sort_values(by='roubo_veiculo', ascending=False)    
    
   
     # Ordenando
    df_roubo_veiculo_outliers_superiores_ordenados = (
        df_roubo_veiculo_outliers_superiores
        .sort_values(by='roubo_veiculo', ascending=False)
        .head(10)
        .sort_values(by='roubo_veiculo', ascending=True)
   )
        

    plt.barh(                                                                                                  # plt abre o gráico, barH = BARRA HORIZONTAL
        df_roubo_veiculo_outliers_superiores_ordenados['munic'],
        df_roubo_veiculo_outliers_superiores_ordenados['roubo_veiculo'],
    )         
        
    plt.title('Ranking dos Municípios com outliers superiores')
       

    plt.show()               #para o gráfico aparecer



except Exception as e:
    print(f'Erro na plotagem do painél {e}')