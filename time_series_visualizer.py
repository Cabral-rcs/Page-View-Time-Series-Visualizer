# time_series_visualizer.py
# Arquivo para visualizar dados de séries temporais do arquivo fcc-forum-pageviews.csv.
# Este código implementa todas as etapas da questão sobre visualização de page views.
# Coloque este código no arquivo time_series_visualizer.py no diretório do projeto.
# Certifique-se de que o arquivo fcc-forum-pageviews.csv está no mesmo diretório.
# Teste usando main.py, que deve chamar as funções draw_line_plot, draw_bar_plot e draw_box_plot.

# Etapa 1: Importar bibliotecas necessárias
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Etapa 2: Importar os dados de "fcc-forum-pageviews.csv" e definir o índice para a coluna 'date'
# Parse_dates=True para converter automaticamente para datetime
df = pd.read_csv('fcc-forum-pageviews.csv', parse_dates=['date'], index_col='date')

# Etapa 3: Limpar os dados filtrando os dias em que as visualizações estavam nos 2,5% superiores ou inferiores
# Calcular percentis 2.5% e 97.5% da coluna 'value' (page views)
lower_bound = df['value'].quantile(0.025)
upper_bound = df['value'].quantile(0.975)
df = df[(df['value'] >= lower_bound) & (df['value'] <= upper_bound)]

# Etapa 4: Criar função draw_line_plot para desenhar um gráfico de linhas
def draw_line_plot():
    # Usa uma cópia do DataFrame 
    df_line = df.copy()
    
    # Configura a figura
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Plota o gráfico de linhas: x='date' (índice), y='value'
    ax.plot(df_line.index, df_line['value'], color='blue', linewidth=1)
    
    # Título
    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    
    # Rótulo eixo x: "Date"
    ax.set_xlabel('Date')
    
    # Rótulo eixo y: "Page Views"
    ax.set_ylabel('Page Views')
    
    # Rotaciona as labels do eixo x para melhor legibilidade
    plt.xticks(rotation=45)
    
    # Ajusta o layout
    plt.tight_layout()
    
    # Salva e retornar a figura 
    fig.savefig('line_plot.png')
    return fig

# Etapa 5: Criar função draw_bar_plot que desenhe um gráfico de barras
def draw_bar_plot():
    # Usa uma cópia do DataFrame 
    df_bar = df.copy()
    
    # Adiciona colunas 'year' e 'month' extraindo do índice datetime
    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month_name()  # Usar nomes completos dos meses
    
    # Agrupa por 'year' e 'month' para calcular a média de page views
    monthly_avg = df_bar.groupby(['year', 'month'])['value'].mean().reset_index()
    
    # Cria uma tabela pivot: anos no índice (eixo x), meses nas colunas (legenda)
    pivot_table = monthly_avg.pivot(index='year', columns='month', values='value')
    
    # Reordena colunas para garantir meses na ordem correta (January a December)
    month_order = ['January', 'February', 'March', 'April', 'May', 'June', 
                   'July', 'August', 'September', 'October', 'November', 'December']
    pivot_table = pivot_table.reindex(columns=month_order)
    
    # Configura a figura
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Plota barras agrupadas
    pivot_table.plot(kind='bar', ax=ax)
    
    # Rótulo eixo x: "Years"
    ax.set_xlabel('Years')
    
    # Rótulo eixo y: "Average Page Views"
    ax.set_ylabel('Average Page Views')
    
    # Configura a legenda: títulos completos dos meses
    ax.legend(title='Months', labels=month_order)
    
    # Rotaciona labels do eixo x
    plt.xticks(rotation=0)  # Anos não precisam de rotação
    
    # Ajusta layout
    plt.tight_layout()
    
    # Salva e retornar a figura 
    fig.savefig('bar_plot.png')
    return fig

# Etapa 6: Criar função draw_box_plot para desenhar dois gráficos de caixa adjacentes
def draw_box_plot():
    # Usa uma cópia do DataFrame 
    df_box = df.copy()
    
    # Reseta o índice para evitar interferências do índice datetime
    df_box = df_box.reset_index()
    
    # Adiciona colunas 'year' e 'month' extraindo do índice datetime
    df_box['year'] = df_box['date'].dt.year
    df_box['month'] = df_box['date'].dt.month
    
    # Garante que a coluna 'value' seja numérica (np.float64) para compatibilidade com Seaborn
    df_box['value'] = pd.to_numeric(df_box['value'], errors='coerce').astype(np.float64)
    
    # Converte 'year' para string para tratá-lo como categórico
    df_box['year'] = df_box['year'].astype(str)
    
    # Verifica e remover valores NaN após conversão 
    df_box = df_box.dropna(subset=['value', 'year', 'month'])
    
    # Cria um DataFrame simplificado com apenas as colunas necessárias
    df_box = df_box[['value', 'year', 'month']].copy()
    
    # Depuração: Imprimir tipos de dados para verificar
    print("Tipos de dados em df_box antes do boxplot:")
    print(df_box.dtypes)
    
    # Patch para contornar o erro np.float do Seaborn
    original_float = getattr(np, 'float', None)
    np.float = np.float64
    
    # Configura a figura com dois subplots adjacentes
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))
    
    # Primeiro gráfico: Year-wise Box Plot (Trend)
    sns.boxplot(data=df_box, x='year', y='value', ax=ax1)
    ax1.set_title('Year-wise Box Plot (Trend)')
    ax1.set_xlabel('Year')
    ax1.set_ylabel('Page Views')
    
    # Segundo gráfico: Month-wise Box Plot (Seasonality)
    # Mapeia meses para nomes (1=Jan, etc.)
    df_box['month_name'] = df_box['month'].map({
        1: 'Jan', 2: 'Feb', 3: 'Mar', 4: 'Apr', 5: 'May', 6: 'Jun',
        7: 'Jul', 8: 'Aug', 9: 'Sep', 10: 'Oct', 11: 'Nov', 12: 'Dec'
    })
    
    sns.boxplot(data=df_box, x='month_name', y='value', ax=ax2, order=['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                                                                        'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])
    ax2.set_title('Month-wise Box Plot (Seasonality)')
    ax2.set_xlabel('Month')
    ax2.set_ylabel('Page Views')
    ax2.tick_params(axis='x', rotation=45)
    
    # Restaura np.float para evitar conflitos
    if original_float is None:
        del np.float
    else:
        np.float = original_float
    
    # Ajusta o layout
    plt.tight_layout()
    
    # Salva e retornar a figura (conforme modelo)
    fig.savefig('box_plot.png')
    return fig