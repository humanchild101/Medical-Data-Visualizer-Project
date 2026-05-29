import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 1 Import the data 
df = pd.read_csv('medical_examination.csv')


# 2 Add an overweight column to the data.
df['overweight'] = np.where((df['weight'] / ((df['height']/100))**2) > 25, 1, 0)


# 3
# Normalize data by making 0 always good and 1 always bad. 
# If the value of cholesterol or gluc is 1, set the value to 0. 
# If the value is more than 1, set the value to 1.
df['cholesterol'] = np.where(df['cholesterol'] == 1, 0, 1)
df['gluc'] = np.where(df['gluc'] == 1, 0, 1)

# 4
def draw_cat_plot():
    # 5 - Create a DataFrame for the cat plot using pd.melt with values from 
    # cholesterol, gluc, smoke, alco, active, and overweight in the df_cat variable.

    df_cat = pd.melt(df, value_vars=['cholesterol', 'gluc', 'smoke', 'alco', 'active', 'overweight'], id_vars='cardio')

    # 6 - Group and reformat the data in df_cat to split it by cardio. 
    # Show the counts of each feature. 
    # You will have to rename one of the columns for the catplot to work correctly.
    df_cat = df_cat.groupby(['cardio', 'variable', 'value']).size().reset_index(name='total')

    # 7 Convert the data into long format and create a chart that shows the value
    # counts of the categorical features using the following method provided 
    # by the seaborn library import: sns.catplot().
    plot = sns.catplot(x='variable', y='total', hue='value', col='cardio', data=df_cat, kind='bar')

    # 8
    fig = plot.figure

    # 9
    fig.savefig('catplot.png')
    return fig

def draw_heat_map():
    # 11
    df_heat = df[((df['ap_lo'] <= df['ap_hi'])) & (df['height'] >= df['height'].quantile(0.025)) & (df['height'] <= df['height'].quantile(0.975)) & (df['weight'] >= df['weight'].quantile(0.025)) & (df['weight'] <= df['weight'].quantile(0.975))]

    # 12
    corr = df_heat.corr()

    # 13
    mask = np.triu(np.ones_like(corr, dtype=bool))




    # 14
    fig, ax = plt.subplots(figsize=(20,20))

    # 15
    sns.heatmap(corr, mask=mask, fmt=".1f", vmax=0.47, vmin = -0.15, annot=True, linewidths=.5,)


    fig.savefig('heatmap.png')
    return fig
