import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 1
df = pd.read_csv("medical_examination.csv")

# 2
df['overweight'] = np.where((df['weight']/(df['height']/100)**2)>25,1,0)

# 3
df["cholesterol"]=np.where(df["cholesterol"]>1,1,0)
df["gluc"]=np.where(df["gluc"]>1,1,0)

# 4
def draw_cat_plot():
    # 5
    df_cat = sorted(["cholesterol", "gluc", "smoke", "alco", "active","overweight"])


    # 6
    df_cat = pd.melt( 
    frame=df,
    id_vars='cardio',
    value_vars=df_cat)
    

    # 7
    figure = sns.catplot(data=df_cat,
    x='variable',
    hue='value',
    row=None,
    col='cardio',
    kind='count').set_axis_labels('variable','total')


    # 8
    fig = figure


    # 9
    fig.savefig('catplot.png')
    return fig


# 10
def draw_heat_map():
    # 11
    df_heat = df.loc[(df['ap_lo'] <= df['ap_hi'])
        & (df['height'] >= df['height'].quantile(0.025))
        & (df['height'] <= df['height'].quantile(0.975))
        & (df['weight'] >= df['weight'].quantile(0.025))
        & (df['weight'] <= df['weight'].quantile(0.975))]

    # 12
    corr = df_heat.corr()

    # 13
    mask = np.zeros_like(corr)
    mask[np.triu_indices_from(mask)] = True


    # 14
    fig, ax = plt.subplots(figsize = (12,12))

    # 15
    ax = sns.heatmap(data=corr, 
                annot=True, 
                fmt=".1f", 
                linewidth=0.5, 
                mask=mask, 
                cbar_kws={"shrink": .4}, 
                square=True, 
                center=0,
                vmin = -0.12,
                vmax=0.27)
    cbar = ax.collections[0].colorbar
    ticks = np.arange(-0.08, 0.25, 0.08)
    cbar.set_ticks(ticks)
    cbar.set_ticklabels([f"{t:.2f}" for t in ticks])


    # 16
    fig.savefig('heatmap.png')
    return fig
