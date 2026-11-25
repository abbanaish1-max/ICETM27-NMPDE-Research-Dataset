#!/usr/bin/env python3
"""Recalculate ICETM27 aggregate metrics, paired statistics and Figures 3-4.

This script operates only on the six archived ten-seed fit_all_*.csv metric files.
It does NOT retrain the historical MLP or regenerate historical train/test samples.
Dependencies: numpy, pandas, scipy, matplotlib.
Run from this directory:
  python code/recompute_seed_metrics_and_figures.py
"""
from pathlib import Path
import math
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data' / 'seed_level_metrics'
OUT = ROOT / 'data' / 'derived'
FIG = ROOT / 'figures'
OUT.mkdir(parents=True, exist_ok=True)
FIG.mkdir(parents=True, exist_ok=True)
REGIMES = ['strong', 'weak', 'rank_deficient']
NOISES = ['05', '10']
REGIME_LABELS = {'strong':'Strong','weak':'Weak','rank_deficient':'Rank deficient'}
NOISE_LABELS = {'05':'0.5%','10':'1.0%'}
REQUIRED = {'regime','noise','seed','param_RMSE_scaled','param_PMSE_scaled','prediction_PMSE','prediction_RMSE','R2','median_l2'}
frames = {}
summary = []
for noise in NOISES:
    for regime in REGIMES:
        path = DATA / f'fit_all_{regime}_{noise}.csv'
        df = pd.read_csv(path)
        if not REQUIRED.issubset(df.columns):
            raise ValueError(f'{path.name}: missing {sorted(REQUIRED-set(df.columns))}')
        if len(df) != 10 or sorted(df.seed.astype(int).tolist()) != list(range(10)):
            raise ValueError(f'{path.name}: expected one row for each seed 0..9')
        metric_cols = sorted(REQUIRED - {'regime','noise','seed'})
        if df[metric_cols].isna().any().any():
            raise ValueError(f'{path.name}: missing metric value')
        df = df.sort_values('seed').reset_index(drop=True)
        frames[(regime,noise)] = df
        row={'noise':NOISE_LABELS[noise],'regime':REGIME_LABELS[regime],'n_seeds':10,'source_file':path.name}
        for col,label in [('param_RMSE_scaled','RMSE_theta'),('param_PMSE_scaled','PMSE_theta'),('prediction_RMSE','RMSE_y'),('prediction_PMSE','PMSE_y'),('R2','R2'),('median_l2','median_L2')]:
            row[label+'_mean'] = float(df[col].mean())
            row[label+'_sd'] = float(df[col].std(ddof=1))
        summary.append(row)
summary_df = pd.DataFrame(summary)
summary_df.to_csv(OUT/'ICETM27_NMPDE_Seed_Level_Recomputed_Summary.csv',index=False,float_format='%.12g')

paired=[]
for noise in NOISES:
    for a_name,b_name in [('strong','weak'),('strong','rank_deficient'),('weak','rank_deficient')]:
        a=frames[(a_name,noise)].param_RMSE_scaled.to_numpy(float)
        b=frames[(b_name,noise)].param_RMSE_scaled.to_numpy(float)
        d=a-b; n=len(d); mean=float(d.mean()); sd=float(d.std(ddof=1)); se=sd/math.sqrt(n)
        tcrit=float(stats.t.ppf(.975,n-1))
        ttest=stats.ttest_rel(a,b)
        wil=stats.wilcoxon(a,b,alternative='two-sided',method='exact',zero_method='wilcox')
        paired.append({'noise':NOISE_LABELS[noise],'contrast':REGIME_LABELS[a_name]+' - '+REGIME_LABELS[b_name],
          'n_paired_seeds':n,'mean_delta_RMSE_theta':mean,'sd_paired_difference':sd,
          'ci95_low':mean-tcrit*se,'ci95_high':mean+tcrit*se,'paired_t_p_two_sided':float(ttest.pvalue),
          'wilcoxon_p_two_sided_exact':float(wil.pvalue),'all_differences_same_sign':bool(np.all(d<0) or np.all(d>0))})
pvals=np.array([r['wilcoxon_p_two_sided_exact'] for r in paired]); order=np.argsort(pvals); adj=np.empty(len(pvals)); running=0.0
for rank,idx in enumerate(order):
    running=max(running,(len(pvals)-rank)*pvals[idx]); adj[idx]=min(1.0,running)
for r,p in zip(paired,adj): r['wilcoxon_p_holm_6_contrasts']=float(p)
paired_df=pd.DataFrame(paired)
paired_df.to_csv(OUT/'ICETM27_NMPDE_Paired_Seed_Statistics_Recomputed.csv',index=False,float_format='%.12g')

# Figure 3: means and sample SD of the joint scaled parameter RMSE.
plot_df=summary_df.copy(); x=np.arange(3); offsets={'0.5%':-0.16,'1.0%':0.16}; markers={'0.5%':'o','1.0%':'s'}
fig,ax=plt.subplots(figsize=(7.6,4.0),dpi=300)
for noise in ['0.5%','1.0%']:
    sub=plot_df[plot_df.noise==noise].set_index('regime').loc[['Strong','Weak','Rank deficient']]
    ax.errorbar(x+offsets[noise],sub.RMSE_theta_mean,yerr=sub.RMSE_theta_sd,fmt=markers[noise],capsize=4,linewidth=1.3,markersize=6,label=f'{noise} noise')
ax.set_xticks(x,['Strong','Weak','Rank deficient']); ax.set_ylabel(r'Joint scaled parameter RMSE ($RMSE_\theta$)')
ax.set_xlabel('Observation regime'); ax.set_title('Parameter recovery across observation designs'); ax.grid(axis='y',alpha=.25)
ax.legend(frameon=False,ncol=2); fig.tight_layout()
fig.savefig(FIG/'Figure3_Parameter_Recovery_RMSE_From_Seed_Files.png',bbox_inches='tight',dpi=300); plt.close(fig)

# Figure 4: six condition means with ±1 sample SD in both axes.
fig,ax=plt.subplots(figsize=(7.2,4.8),dpi=300); markers={'0.5%':'o','1.0%':'s'}
for _,r in plot_df.iterrows():
    ax.errorbar(r.RMSE_y_mean,r.RMSE_theta_mean,xerr=r.RMSE_y_sd,yerr=r.RMSE_theta_sd,fmt=markers[r.noise],capsize=3,markersize=6,label=f"{r['regime']} / {r['noise']}",linewidth=1.2,elinewidth=1.0)
ax.set_xlabel(r'Observation prediction RMSE ($RMSE_y$)'); ax.set_ylabel(r'Joint scaled parameter RMSE ($RMSE_\theta$)')
ax.set_title('Prediction–identification gap'); ax.grid(alpha=.25)
ax.legend(frameon=False,fontsize=8,ncol=3,loc='upper center',bbox_to_anchor=(0.5,-0.17))
fig.tight_layout(rect=[0,0.06,1,1]); fig.savefig(FIG/'Figure4_Prediction_Identification_Gap_From_Seed_Files.png',bbox_inches='tight',dpi=300); plt.close(fig)
print('Recomputed summary, paired statistics, Figure 3 and Figure 4.')
print('Note: no historical MLP training, data/noise generation, or 800-candidate design search is performed.')
