"""Replot the existing exported events; no new experiments or invented values."""
import csv
from pathlib import Path
import hashlib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

source = Path(r'C:\Users\cyril\OneDrive\Documents\01_Etudes\Double_Diplome_ETS\MGL870_Architecture_Logicielle\Projet_Individuel\results\failure_comparison_v1\trials.csv')
with source.open(encoding='utf-8',newline='') as f:
    rows = [r for r in csv.DictReader(f) if r['fault']=='True' and r['close_from_t0_ms']]
assert len(rows)==10
markers = [('closure_to_ready_ms','Replacement ready','o','#333333'),
           ('reopen_A_from_close_ms','A admission reopens','v','#643B87'),
           ('first_reply_A_from_close_ms','First validated A reply','D','#2979B9'),
           ('first_reply_B_from_close_ms','First validated B reply','s','#D05A3A')]
fig,ax = plt.subplots(figsize=(13,7.4))
fig.subplots_adjust(left=.29,right=.98,top=.85,bottom=.24)
labels=[]
for i,r in enumerate(rows):
    phase='Main' if r['phase']=='main' else 'Queue diagnostic'
    labels.append(f"{phase} · {r['sequence_id']} / repeat {r['repetition']} · {r['arm']}")
    if r['closure_to_ready_ms']:
        ax.hlines(i,0,float(r['closure_to_ready_ms'])/1000,color='#bcc3cb',lw=1,zorder=1)
    for field,label,marker,color in markers:
        if r[field]:
            ax.scatter(float(r[field])/1000,i,marker=marker,color=color,s=50,zorder=3)
ax.set_yticks(range(len(rows)),labels=labels,fontsize=11)
ax.tick_params(axis='y',length=0,pad=12)
ax.set_ylim(-.6,len(rows)-.4)
ax.set_xlabel('Seconds since admission closed for the affected stream',fontsize=12,labelpad=10)
ax.grid(axis='x',alpha=.2)
ax.spines[['top','right','left']].set_visible(False)
fig.text(.05,.95,'Worker failure → return of validated replies',fontsize=21,color='#1b2b41')
fig.text(.05,.895,'Existing campaign · all 10 fault trials · markers show recorded events, not guarantees',fontsize=12,color='#596371')
handles=[Line2D([0],[0],marker=m,color='none',markerfacecolor=c,markeredgecolor=c,markersize=8,label=l) for _,l,m,c in markers]
fig.legend(handles=handles,loc='lower center',bbox_to_anchor=(.5,.065),ncol=2,frameon=False,fontsize=11)
fig.text(.05,.025,'B3 = both streams in one process · P1_off = one owner per stream, snapshots disabled · Missing marker = no recorded event',fontsize=10,color='#596371')
output=Path(__file__).resolve().parents[1]/'dist/assets/tta-recovery-clear.png'
fig.savefig(output,dpi=160,facecolor='white')
print(f'{output}\nCSV SHA256: {hashlib.sha256(source.read_bytes()).hexdigest()}')
