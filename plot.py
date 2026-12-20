from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
Path('charts').mkdir(exist_ok=True)
for name,title in [('history','Payment difficulty by previous application outcome'),('NAME_CONTRACT_TYPE','Payment difficulty by contract type')]:
    data=pd.read_csv('results/'+name+'.csv',index_col=0).sort_values('rate_pct')
    fig,ax=plt.subplots(figsize=(8,2.7))
    bars=ax.barh(data.index,data.rate_pct,height=.55,color='#087874')
    ax.bar_label(bars,fmt='%.2f%%',padding=4)
    ax.set_xlim(0,12.5)
    ax.set_xticks([])
    ax.spines[:].set_visible(False)
    ax.set_title(title,loc='left',weight='bold',pad=14)
    fig.tight_layout()
    fig.savefig('charts/'+name+'.png',dpi=150)
    plt.close(fig)
