# Observar estelionato mês a mês

import pandas as pd  
import numpy as np  
import matplotlib.pyplot as plt
 

# Conectando os dados

try:
    print('Obtendo dados')
    ENDERECO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    # 'UTF-8', 'iso-8859-1', latin, cp1252
    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep=';',encoding='iso-8859-1')
    print(df_ocorrencias)

    # Delimitando as variáveis
    df_estelionato = df_ocorrencias[['mes_ano', 'munic', 'estelionato']]

    # agrupando e quantidade de ocorrência por mês
    df_estelionato = df_estelionato.groupby(['mes_ano', 'munic']).sum(['estelionato']).reset_index()
    print(df_estelionato.head())

except Exception as e:
    print(f'Erro ao obter dados {e}')

# Obtendo padrão de estelionato
try:
    
    print('Obtendo informações do padrão de estelionato')
    array_estelionato = np.array(df_estelionato['estelionato'])

    # Medidas de tendência central

    media = np.mean(array_estelionato)
    mediana = np.median(array_estelionato)
    distancia_media_mediana = ((media - mediana) / mediana) * 100 

# Printando tendência central
    print('\nMedidas de tendência central')
    print(30*'=')
    print(f'\nMédia: {media:.2f}')
    print(f'\nMediana: {mediana:.2f}')
    print(f'\ndistancia_media_mediana: {media:.2f}')


except Exception as e:
    print(f'Erro ao obter informações {e}')

# Obtendo medidas estatísticas
try:
    q1 = np.quantile(array_estelionato, .25)
    q2 = np.quantile(array_estelionato, .50)
    q3 = np.quantile(array_estelionato, .75)

    print('\nMedidas de posição')
    print(30*'=')
    print(f'Q1: {q1}')
    print(f'Q2: {q2}')
    print(f'Q3: {q3}')

    # Menores
    df_estelionato_menores = df_estelionato[df_estelionato['estelionato'] < q1]

    # Maiores
    df_estelionato_maiores = df_estelionato[df_estelionato['estelionato'] > q3]

    print('\nMenores')
    print(30*'=')
    print(df_estelionato_menores.sort_values(by='estelionato'))

    print('\nMaiores')
    print(30*'=')
    print(df_estelionato_maiores.sort_values(by='estelionato',ascending=False))

except Exception as e:
    print(f'Erro ao obter informações {e}')
    
# Medidas de Dispersão
    maximo = np.max(array_estelionato)
    minimo = np.min(array_estelionato)
    amplitude_total = maximo - minimo

    print('\nMedida de dispersão')
    print(30*"=")
    print(f'Maximo: {maximo}')
    print(f'Minimo: {minimo}')
    print(f'Amplitude_total: {amplitude_total}')

# Intervalo INterquartil
    iqr = q3 - q1

# Limite Inferior
    limite_inferior = q1 - (1.5 * iqr)

# Limite Superior
    limite_superior = q3 + (1.5 * iqr)
    print()
    