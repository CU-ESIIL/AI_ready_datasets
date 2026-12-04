"""Build the ten-page synthesis from retained aggregate outputs only; never fit/read sources.

Run: python scripts/build_embedding_utility_report.py
Dependencies: matplotlib, numpy, reportlab, pypdf (declared validation extras).
"""
from pathlib import Path
import csv, hashlib, json, re, html
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'reports/embedding_utility'; FIG=OUT/'figures'; FIG.mkdir(exist_ok=True)
FV=OUT/'fire_vase'; M=FV/'milestone-8'
SOURCES={
 'S0': ['reports/embedding_utility/results/first-benchmarks.md','docs/mosaiks-embeddings.md','docs/analysis/embedding-utility.md','reports/embedding_utility/results/first-benchmarks-v1/scores.csv'],
 'S1': ['reports/embedding_utility/fire_vase/results/milestone-1-v1/report.md'],
 'S2': ['reports/embedding_utility/fire_vase/results/milestone-2-v2/report.md'],
 'S3': ['reports/embedding_utility/fire_vase/results/milestone-3-v1/report.md'],
 'S4': ['reports/embedding_utility/fire_vase/results/milestone-4-learning-v1/evaluation.json','reports/embedding_utility/fire_vase/results/milestone-4-learning-v1/materialization.json','reports/embedding_utility/fire_vase/learned-protocol-m4-v1.md'],
 'S5': ['reports/embedding_utility/fire_vase/results/milestone-5-transfer-v1/evaluation.json','reports/embedding_utility/fire_vase/results/milestone-5-transfer-v1/retrieval.json','reports/embedding_utility/fire_vase/transfer-protocol-m5-v1.md'],
 'S6': ['reports/embedding_utility/fire_vase/milestone-6/unsupported-claims.md','reports/embedding_utility/fire_vase/milestone-7/unsupported-claims.md'],
 'S7': ['reports/embedding_utility/fire_vase/milestone-7-3-execution/census.json','reports/embedding_utility/fire_vase/milestone-7-3-execution/population-summary.json'],
 'S8': ['reports/embedding_utility/fire_vase/milestone-8/'+f for f in ['feature-construction.json','training-complete.json','methods.md','information-preservation.csv','pca-inverse-recovery.csv','independent-reference-validation.json','retrieval-population-weighted.csv','retrieval-uncertainty.csv','secondary-prediction.csv','secondary-prediction-paired.csv','property-eligibility.csv','lifecycle-workload.csv','lifecycle-reuse-scenarios.csv','lifecycle-scope.json','probe-correction.json','unsupported-claims.md','paired-statistical-comparisons.csv']]
}
# Verify all citations before authoring anything.
for files in SOURCES.values():
 for f in files: assert (ROOT/f).is_file(),f

def rows(f):return list(csv.DictReader((M/f).open()))
def one(data,**kw):
 found=[r for r in data if all(str(r[k])==str(v) for k,v in kw.items())]
 assert len(found)==1,(kw,len(found));return found[0]
def load(p):return json.loads(p.read_text())
info=rows('information-preservation.csv');retr=rows('retrieval-population-weighted.csv');pred=rows('secondary-prediction.csv');paired=rows('secondary-prediction-paired.csv');life=rows('lifecycle-workload.csv')
m4=load(FV/'results/milestone-4-learning-v1/evaluation.json');cache=load(FV/'results/milestone-4-learning-v1/materialization.json');m5=load(FV/'results/milestone-5-transfer-v1/evaluation.json')
construction=load(M/'feature-construction.json');train=load(M/'training-complete.json');census=load(FV/'milestone-7-3-execution/census.json');summary=load(FV/'milestone-7-3-execution/population-summary.json')
print('Population summary keys:',list(summary))
TEAL='#176C73'; BLUE='#477BB0'; ORANGE='#B76543'; INK='#213442'; GREY='#71818A'; LIGHT='#E9F1F2'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.labelsize':10,'axes.titlesize':12,'axes.titleweight':'bold','axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#B9C4C9','axes.labelcolor':INK,'text.color':INK,'xtick.color':INK,'ytick.color':INK,'svg.fonttype':'none','pdf.fonttype':42,'figure.facecolor':'white'})
figure_map={}
def save(fig,name,source,selector):
 for ext in ['png','pdf','svg']:fig.savefig(FIG/f'{name}.{ext}',dpi=300,bbox_inches='tight',facecolor='white')
 plt.close(fig);figure_map[name]={'sources':source,'selector':selector}
def box(ax,x,y,w,h,text,fc=LIGHT,size=10):
 ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.018,rounding_size=0.02',facecolor=fc,edgecolor='none'))
 ax.text(x+w/2,y+h/2,text,ha='center',va='center',fontsize=size,color=INK)
def arrow(ax,a,b,label=None):
 ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='->',color=GREY,lw=1.3))
 if label:ax.text((a[0]+b[0])/2,(a[1]+b[1])/2+.035,label,ha='center',fontsize=9,color=GREY)
# 1 conceptual routes.
fig,ax=plt.subplots(figsize=(7.2,2.5));ax.set(xlim=(0,1),ylim=(0,1));ax.axis('off')
for x,label in zip([.02,.28,.54,.80],['Native\nobservations','Scientific\nproperties','Learned\ncoordinates','Scientific\nanswer']):
 box(ax,x,.50,.17,.25,label,fc='#DCEADD' if x==.80 else LIGHT,size=10)
for x in [.19,.45,.71]:arrow(ax,(x,.625),(x+.09,.625))
ax.text(.02,.96,'A representation must earn its extra steps',fontsize=13,weight='bold')
ax.text(.365,.40,'May discard detail',ha='center',fontsize=9,color=ORANGE)
ax.text(.625,.40,'Fitting / approximation',ha='center',fontsize=9,color=ORANGE)
ax.plot([.105,.105,.885],[.50,.20,.20],color=GREY,lw=1.3);arrow(ax,(.885,.20),(.885,.50))
ax.text(.50,.06,'Validated native operations and direct models provide alternative routes',ha='center',fontsize=9,color=TEAL)
save(fig,'01-pathways',['S1','S4','S8'],'Conceptual synthesis; no quantitative values')
# 2 census (counts independently checked against population summary and training output).
counts=np.array([161200,47992,69673]);assert counts.sum()==construction['native_fire_ids']==census['counts']['native']['fires'];assert construction['native_rows_decoded']==census['counts']['native']['rows']==627033
# Count cells must exist in native census aggregate summary, not merely prose.
assert all(str(n) in json.dumps(summary) for n in counts[:2]),'population summary reconciliation'
fig,ax=plt.subplots(figsize=(7.2,3.0),layout='constrained');ax.barh(['1 observation','2 observations','3+ observations'],counts,color=[TEAL,BLUE,'#A6BDC7'],height=.58);ax.invert_yaxis();ax.set_xlim(0,195000);ax.set_xlabel('Native fire IDs (complete retained-source census)');ax.set_title('Three quarters of recorded fires have only one or two observations',loc='left',fontsize=11)
for i,n in enumerate(counts):ax.text(n+3000,i,f'{n:,}  |  {n/counts.sum():.2%}',va='center',fontsize=10)
ax.ticklabel_format(style='plain',axis='x');ax.grid(axis='x',alpha=.14);ax.set_axisbelow(True)
save(fig,'02-population',['S7','S8'],'S7 population-summary history counts; S8 feature-construction totals; census counts.native')
# 3 recovery: linear heads all training, exact reference separate.
methods=['raw_state','pca-request16','supervised-16','self_supervised-16','multitask-16'];labels=['Raw state + ridge','PCA rank 13 + ridge','Count-trained 16 + ridge','Autoencoded 16 + ridge','Multitask 16 + ridge'];rec=[one(info,method=m,probe='linear_ridge',fraction='1.0',stratum='all',property='log_observed_total') for m in methods];values=[float(r['mse']) for r in rec]
fig,ax=plt.subplots(figsize=(7.2,3.0),layout='constrained');ax.scatter(values,range(5),s=70,c=[GREY,BLUE,ORANGE,TEAL,'#74894B']);ax.set(yticks=range(5),yticklabels=labels,xscale='log',xlim=(1e-12,2),xlabel='Standardized log1p-total MSE (lower is better)');ax.invert_yaxis();ax.set_title('Learned heads approximate a property available exactly upstream',loc='left',fontsize=11)
for i,v in enumerate(values):ax.annotate(f'{v:.2g}',(v,i),xytext=(7,0),textcoords='offset points',va='center',fontsize=9)
ax.text(.02,.06,'Native exact reference: MSE = 0 (outside log scale)',transform=ax.transAxes,color=TEAL,fontsize=9,bbox=dict(fc='white',ec='none'));ax.grid(axis='x',alpha=.15)
save(fig,'03-recovery',['S8'],'information-preservation: property=log_observed_total, fraction=1.0, stratum=all, probe=linear_ridge; selected methods; native reference independently validated')
# 4 retrieval coordinate vs head.
rm=['cached_native','pca-request16','self_supervised-16','multitask-16'];lab=['Native property','PCA rank 13','Autoencoded 16','Multitask 16'];coord=[];heads=[]
for m in rm:
 coord.append(float(one(retr,method=m,route='exact_property_index' if m=='cached_native' else 'coordinates',property='log_observed_total')['precision_at10']));heads.append(float(one(retr,method=m,route='exact_property_index' if m=='cached_native' else 'supervised_linear_ridge',property='log_observed_total')['precision_at10']))
fig,ax=plt.subplots(figsize=(7.2,3.0),layout='constrained');y=np.arange(4);ax.barh(y-.15,coord,.27,label='Coordinate distance / native property index',color=BLUE);ax.barh(y+.15,heads,.27,label='Trained linear property head / native index',color=TEAL);ax.set(yticks=y,yticklabels=lab,xlim=(0,1.15),xlabel='Population-weighted precision@10 (higher is better)');ax.invert_yaxis();ax.set_title('A recoverable property can still have the wrong neighbors',loc='left',fontsize=11)
for i,(a,b) in enumerate(zip(coord,heads)):
 ax.text(a+.012,i-.15,f'{a:.3f}',va='center',fontsize=8);ax.text(b+.012,i+.15,f'{b:.3f}',va='center',fontsize=8)
coordinate_intervals=[]
for i,m in enumerate(rm[1:],1):
 u=one(rows('retrieval-uncertainty.csv'),artifact=f'retrieval-{m}-0-errors.npz',property='log_observed_total');coordinate_intervals.append(u)
 ax.errorbar(coord[i],i-.15,xerr=[[coord[i]-float(u['conditional_stratified_query_ci_low'])],[float(u['conditional_stratified_query_ci_high'])-coord[i]]],color=INK,capsize=3,fmt='none')
ax.text(.0,-.26,'Blue: coordinate distance    Teal: trained linear property head',transform=ax.transAxes,fontsize=8,color=GREY)
save(fig,'04-retrieval',['S8'],'retrieval-population-weighted property=log_observed_total; exact_property_index, coordinates, supervised_linear_ridge; full-training rows; coordinate query intervals from retrieval-uncertainty')
# 5 observed predictions and synthetic transfer with retained intervals.
pm=['raw_state-linear','raw_state-nonlinear','self_supervised-16-linear','direct_neural'];pl=['Raw linear','Raw nonlinear','Learned 16 + linear','Direct neural'];pv=[one(pred,input_depth=1,horizon=1,parent_history_stratum='all',method=m) for m in pm];pvals=[float(r['fire_mean_log_growth_mse']) for r in pv];effect=one(paired,depth=1,horizon=1,method='self_supervised16-linear')
fig,(a,b)=plt.subplots(1,2,figsize=(7.2,3.15),layout='constrained',gridspec_kw={'width_ratios':[1.1,1]});a.barh(pl,pvals,color=[GREY,GREY,TEAL,BLUE]);a.invert_yaxis();a.set_xlim(0,.225);a.set_xlabel('Fire-mean log1p-growth MSE');a.set_title('Observed: modest next-day gain',loc='left',fontsize=10)
for i,v in enumerate(pvals):a.text(v+.003,i,f'{v:.5f}',va='center',fontsize=8)
# Convert raw-minus-method retained intervals to method-minus-raw explicitly.
tasks=['B','C','D'];effects=[];low=[];high=[]
for t in tasks:
 p=m5['frozen_A'][t]['paired_vs_raw'];v=-p['raw_minus_method_mean_squared_loss'];ci=p['descriptive_fire_resampling_95_interval'];effects.append(v);low.append(v-(-ci[1]));high.append(-ci[0]-v)
b.errorbar(effects,range(3),xerr=[low,high],fmt='o',capsize=3,color=ORANGE);b.axvline(0,color=GREY,lw=1);b.set(yticks=range(3),yticklabels=['3-day total\n(log MSE)','Future > recent\n(Brier score)','Variability\n(log MSE)'],xlabel='Frozen encoder loss minus raw loss');b.invert_yaxis();b.set_title('Synthetic: transfer is not free',loc='left',fontsize=10);b.grid(axis='x',alpha=.15)
save(fig,'05-prediction',['S4','S5','S8'],'S8 secondary-prediction depth=1,horizon=1,parent_history_stratum=all; S5 frozen_A B/C/D paired_vs_raw, sign-reversed intervals; independent units per task')
# 6 cost separate panels, units explicit. M8 fixed vs batch labels in separate aligned lanes.
fig,(a,b)=plt.subplots(1,2,figsize=(7.2,3.35),layout='constrained',gridspec_kw={'width_ratios':[1,1.15]});keys=['on_demand_encoder_plus_probe','stored_embedding_plus_same_probe','raw_features_plus_probe','cached_complete_prediction'];cl=['Encode + head','Stored vector + head','Raw prefix + ridge','Cached answer'];cv=[cache[k]['median_ns']/1000 for k in keys];a.barh(cl,cv,color=[ORANGE,BLUE,GREY,TEAL]);a.set_xscale('log');a.invert_yaxis();a.set_xlabel('Median warm query time (microseconds)');a.set_title('Synthetic: reuse removes work',loc='left',fontsize=10)
for i,v in enumerate(cv):a.annotate(f'{v:g}',(v,i),xytext=(4,0),textcoords='offset points',va='center',fontsize=8)
a.set_xlim(.04,150)
cm=['cached_native','cached_complete_answers','pca-request16','self_supervised-16','self_supervised-16-on-demand'];cost=[one(life,method=m) for m in cm];bl=['Native state','Answer dictionary','PCA rank 13','Stored learned 16','On-demand learned 16'];y=np.arange(5);b.scatter([float(r['batch_serving_seconds'])*1000 for r in cost],y,c=[TEAL,GREY,BLUE,BLUE,ORANGE],s=40);b.set(yticks=y,yticklabels=bl,xscale='log',xlabel='Warm 4,096-fire batch time (milliseconds)');b.invert_yaxis();b.set_title('Observed: exact state is cheap',loc='left',fontsize=10)
for i,r in enumerate(cost):b.annotate(f"prep {float(r['measured_fixed_component_seconds']):.2f} s",(float(r['batch_serving_seconds'])*1000,i),xytext=(5,4),textcoords='offset points',fontsize=7)
b.set_xlim(.015,7);b.grid(axis='x',alpha=.15)
save(fig,'06-cost',['S4','S8'],'S4 materialization median_ns/1000; S8 lifecycle-workload batch_serving_seconds*1000 and measured_fixed_component_seconds; different workloads never pooled')
# 7 evidence matrix, categorical no quantitative rank.
fig,ax=plt.subplots(figsize=(7.2,3.3));ax.set(xlim=(0,1),ylim=(0,1));ax.axis('off');ax.text(.0,.98,'Where the evidence helps - and where it stops',fontsize=13,weight='bold')
entries=[('Supplied scalar answers','Added approximation / cost','Observed state',ORANGE),('Future-property prediction','Limited, baseline-dependent gain','Synthetic + observed',TEAL),('Property / pattern retrieval','Metric and supervision determine value','Distinct relevance rubrics',BLUE),('Repeated identical requests','Caching helps; answer caches compete','Local timing only',TEAL),('Ecological inference /\noperational forecasts','Not demonstrated','Independent targets needed',GREY),('Real-agent / multimodal\nutility','Not demonstrated','No qualifying evaluation',GREY)]
for i,(q,f,scope,col) in enumerate(entries):
 yy=.80-i*.14;ax.add_patch(FancyBboxPatch((0,yy-.045),1,.12,boxstyle='round,pad=0.005',fc='#F3F6F7',ec='none'));ax.text(.02,yy+.005,q,fontsize=9.3,weight='bold',va='center');ax.text(.44,yy+.022,f,fontsize=9,color=col);ax.text(.44,yy-.020,scope,fontsize=8,color=GREY)
save(fig,'07-evidence',['S0','S4','S5','S8'],'Qualitative evidence synthesis; no numerical score or cross-study meta-analysis')
# 8 decision framework, branching from a vertical chain.
fig,ax=plt.subplots(figsize=(7.2,3.9));ax.set(xlim=(0,1),ylim=(0,1));ax.axis('off');ax.text(.01,.97,'Start with the question, then require a measured advantage',fontsize=12,weight='bold')
questions=['Validated native operation answers exactly?','Inexpensive summary answers adequately?','Learned map improves a meaningful task?','Beats strong direct-model baselines?','Benefit pays full lifecycle / interpretation cost?'];ys=[.82,.65,.48,.31,.14]
for i,(q,y) in enumerate(zip(questions,ys)):
 box(ax,.02,y-.045,.57,.105,q,size=9)
 if i<4:arrow(ax,(.30,y-.045),(.30,ys[i+1]+.06));ax.text(.32,y-.09,'No' if i<2 else 'Yes',fontsize=8,color=GREY)
box(ax,.72,.775,.25,.105,'Use native data',fc='#DCEADD',size=10);arrow(ax,(.59,.83),(.72,.83));ax.text(.64,.855,'Yes',fontsize=8)
box(ax,.72,.605,.25,.105,'Use interpretable\nsummaries',fc='#DCEADD',size=10);arrow(ax,(.59,.66),(.72,.66));ax.text(.64,.685,'Yes',fontsize=8)
box(ax,.72,.095,.25,.105,'Use learned\nrepresentations',fc='#DCEADD',size=10);arrow(ax,(.59,.15),(.72,.15));ax.text(.64,.175,'Yes',fontsize=8)
ax.text(.73,.43,'If any evidence test fails:\nretain the simpler baseline\nor revise the question.',fontsize=9,color=ORANGE,ha='left');ax.text(.72,.015,'Proposed framework; review still required',fontsize=7,color=GREY)
save(fig,'08-decision',['S4','S5','S8'],'Evidence-informed proposed framework, not independently validated')
# Build PDF directly from editable manuscript; explicit page breaks are the sole layout boundaries.
fonts=Path('/System/Library/Fonts/Supplemental')
for name,file in [('Body','Arial.ttf'),('BodyBold','Arial Bold.ttf'),('BodyItalic','Arial Italic.ttf'),('Display','Georgia.ttf')]:
 pdfmetrics.registerFont(TTFont(name,str(fonts/file)))
pdfmetrics.registerFontFamily('Body',normal='Body',bold='BodyBold',italic='BodyItalic',boldItalic='BodyBold')
styles={
 'body':ParagraphStyle('body',fontName='Body',fontSize=10.4,leading=14.6,textColor=colors.HexColor(INK),spaceAfter=9),
 'caption':ParagraphStyle('caption',fontName='Body',fontSize=8.1,leading=11,textColor=colors.HexColor(GREY),spaceAfter=12),
 'heading':ParagraphStyle('heading',fontName='Display',fontSize=25,leading=30,textColor=colors.HexColor(INK),spaceAfter=17),
 'sub':ParagraphStyle('sub',fontName='BodyBold',fontSize=12,leading=16,textColor=colors.HexColor(TEAL),spaceAfter=8),
}
text=(OUT/'are_embeddings_worth_it.md').read_text();pages=text.split('<!-- pagebreak -->');assert len(pages)==10
pdf=OUT/'are_embeddings_worth_it.pdf';c=canvas.Canvas(str(pdf),pagesize=(612,792),pageCompression=1);c.setTitle('Are Embeddings Worth It?');c.setAuthor('AI-ready datasets research synthesis');c.setSubject('Evidence through 30 November 2026; observed scalar-state and synthetic representation utility')
page_sources=['S1 / S4 / S8','S0-S8','S7 / S8','S8','S5 / S8','S4 / S5 / S8','S4 / S8','S0 / S4 / S5 / S8','S4 / S5 / S8','Proposed next experiment; see source manifest']
layout=[]
def markup(s):
 s=html.escape(s);s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s);s=re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)',r'<i>\1</i>',s);return s
for number,page in enumerate(pages,1):
 c.setFillColor(colors.HexColor(TEAL));c.rect(48,751,29,3,fill=1,stroke=0);c.setFont('BodyBold',8);c.drawString(86,749,'EMBEDDING UTILITY  /  RESEARCH SYNTHESIS');c.setFont('Body',8);c.drawRightString(564,749,'30 NOV 2026');y=721
 blocks=re.split(r'\n\s*\n',page.strip())
 for block in blocks:
  block=block.strip()
  if block.startswith('# '):
   if number==1:
    pp=Paragraph('Are Embeddings<br/>Worth It?',ParagraphStyle('cover',parent=styles['heading'],fontSize=36,leading=40));w,h=pp.wrap(516,700);pp.drawOn(c,48,y-h);y-=h+14
   continue
  if block.startswith('## '):
   label=block[3:];label=re.sub(r'^\d+ \| ','',label)
   if number==1:continue
   st='heading'
  elif block.startswith('### '):label=block[4:];st='sub'
  elif block.startswith('!['):
   image=re.search(r'\((.+?)\)',block).group(1);path=OUT/image
   from PIL import Image
   iw,ih=Image.open(path).size;h=516*ih/iw; h=min(h,145 if number==1 else (215 if number==7 else 235)); width=h*iw/ih
   # Figures preserve aspect ratio and center in the text measure.
   c.drawImage(str(path),48+(516-width)/2,y-h,width=width,height=h,mask='auto');y-=h+9;continue
  else:label=block.replace('\n',' ');st='caption' if (block.startswith('*Figure') or block.startswith('*Roadmap') or block.startswith('*Evidence')) else 'body'
  pp=Paragraph(markup(label),styles[st]);w,h=pp.wrap(516,700);pp.drawOn(c,48,y-h);y-=h+styles[st].spaceAfter
  assert y>=62,(number,'content overflow',y,block[:100])
 c.setStrokeColor(colors.HexColor('#D8E1E4'));c.line(48,49,564,49);c.setFont('Body',7.2);c.setFillColor(colors.HexColor(GREY));c.drawString(48,35,'Sources: '+page_sources[number-1]+'  |  Full paths and hashes: source_manifest.md');c.drawRightString(564,21,f'{number:02d} / 10');layout.append({'page':number,'content_bottom_pt':round(y,1),'footer_top_pt':49});c.showPage()
c.save();reader=PdfReader(pdf);assert len(reader.pages)==10
for i,p in enumerate(reader.pages):assert len(p.extract_text())>700,(i,'empty page')
# Guard rounded narrative claims as well as the figure data selections.
assert train['train_fires']==194980 and train['test_fires']==41991 and train['neural_checkpoints']==75
assert np.allclose(coord,[1,.8573799182304038,.8539122428403116,.8982180347765611],rtol=0,atol=1e-12)
assert np.allclose(pvals,[.18553215292529718,.18218174883115382,.1820411518133445,.18252873234570527],rtol=0,atol=1e-12)
assert all(int(r['test_fires'])==11539 and int(r['dependent_test_windows'])==29524 for r in pv)
assert np.allclose([m4[k]['test']['mse_log1p'] for k in ['raw_ridge','learned4_ridge','mlp_end_to_end']],[.060737,.060796,.060521],rtol=0,atol=5e-7)

# Auditable selected values, source identities and reproducible figure mapping.
claim_records={
 'C1 population':{'fires':int(counts.sum()),'rows':construction['native_rows_decoded'],'counts':counts.tolist(),'one_or_two_percent':float(counts[:2].sum()/counts.sum()*100),'source':'S7 census/population-summary; S8 feature-construction'},
 'C2 whole-fire split':{'train':train['train_fires'],'test':train['test_fires'],'validation':int(counts.sum())-train['train_fires']-train['test_fires'],'source':'S8 training-complete; validation by subtraction, corroborated by methods'},
 'C3 recovery':rec,
 'C4 PCA numerical inverse':one(rows('pca-inverse-recovery.csv'),requested_dimension=16,effective_rank=13,stratum='all',property='log_observed_total'),
 'C5 retrieval':{'methods':rm,'coordinate':coord,'linear_head':heads,'conditional_coordinate_intervals':coordinate_intervals},
 'C6 synthetic prediction':{k:m4[k]['test'] for k in ['raw_ridge','learned4_ridge','mlp_end_to_end']},
 'C7 observed prediction':{'rows':pv,'relative_improvement_percent':100*(pvals[0]-pvals[2])/pvals[0],'paired':effect},
 'C8 synthetic transfer':{t:m5['frozen_A'][t]['paired_vs_raw'] for t in tasks},
 'C9 synthetic caching':{k:cache[k] for k in keys},
 'C10 observed costs':cost,
 'C11 numeric storage':{m:one(life,method=m)['numeric_representation_storage_bytes'] for m in ['cached_native','self_supervised-16']},
 'C12 fits':{'primary_neural_checkpoints':train['neural_checkpoints'],'source':'S8 training-complete.json'},
}
# Do not serialize per-fire losses in the compact report audit: retained original S5 file owns them.
for v in claim_records['C8 synthetic transfer'].values():v.pop('per_fire_differences',None)
(OUT/'report_verified_values.json').write_text(json.dumps(claim_records,indent=2)+'\n')
manifest=['# Source manifest: Are Embeddings Worth It?','','Evidence cutoff: 30 November 2026. This report reads retained aggregate results only. It does not fit models, read native observation rows or change historical results. Report synthesis does not authenticate science approval, grant source rights or authorize redistribution.','','## Reproduce','','```sh','python scripts/build_embedding_utility_report.py','pdftoppm -scale-to 1600 -png reports/embedding_utility/are_embeddings_worth_it.pdf /tmp/embedding-report-page','```','','Python dependencies: matplotlib, numpy, reportlab, pypdf and Pillow. The layout uses macOS Arial/Georgia fonts; change the explicit font paths for another host. PDF, SVG and 300 dpi PNG figure formats are emitted. The editable Markdown is the narrative source of truth.','','## Source key and retained inputs','']
for sid,files in SOURCES.items():
 manifest+=['### '+sid,'']
 for f in files:
  sha=hashlib.sha256((ROOT/f).read_bytes()).hexdigest();manifest+=[f'- [{Path(f).name}]({str(Path(f).relative_to("reports/embedding_utility")) if f.startswith("reports/embedding_utility/") else "../../"+f}) — SHA-256 `{sha}`']
 manifest+=['']
manifest+=['## Figure audit','','All figures are generated by [the report builder](../../scripts/build_embedding_utility_report.py); none is a new experiment. Conceptual figures have no numerical axes.','']
for name,v in figure_map.items():manifest += [f'### {name}','','[PNG](figures/'+name+'.png) · [PDF](figures/'+name+'.pdf) · [SVG](figures/'+name+'.svg)','','Sources: '+', '.join(v['sources'])+'. Selector/derivation: '+v['selector']+'.','']
manifest+=['## Quantitative claim audit','','Exact selected values and CSV row keys are retained in [report_verified_values.json](report_verified_values.json). This audit covers the text, figures and supporting verification values; not every audited value is printed in the report. Display values are rounded only after selection.','', '| Report claim | Source / selector | Experiment or evaluation script |','| --- | --- | --- |']
claims=[
 ('Population and 75.02% short histories; split sizes (p3)','C1-C2; S7 counts.native and history histogram; S8 feature/training totals','src/dataset_prototype/embedding_study/population_profile.py; scripts/run_fire_vase_milestone8.py'),
 ('Ten properties, support bits, 75 fits (p4)','C12; S8 methods and training-complete; 3 objectives x 5 dimensions x 5 fractions','src/dataset_prototype/embedding_study/observed_state.py; scripts/run_fire_vase_milestone8.py'),
 ('Recovery MSE and numerical PCA inverse (p4)','C3-C4; full-training, all-strata, log_observed_total, linear_ridge; inverse has no fitted labels','scripts/evaluate_fire_vase_milestone8.py; scripts/extend_fire_vase_milestone8.py'),
 ('Observed-total P@10, 4096 queries, gallery (p5)','C5; full-gallery population-weighted table; S8 methods; interval conditional on queries/gallery/models','scripts/evaluate_fire_vase_milestone8.py; scripts/statistics_fire_vase_milestone8.py'),
 ('Synthetic next-day MSE and sample size (p6)','C6; S4 evaluation test.mse_log1p, n=256 dependent prefixes, 64 fires','src/dataset_prototype/embedding_study/learned_experiment.py'),
 ('Three synthetic transfer tasks and intervals (p6)','C8; S5 frozen_A versus raw; sign-reverse retained raw-minus-method intervals for plotting','src/dataset_prototype/embedding_study/transfer_runner.py'),
 ('Synthetic retrieval ordering (p5, qualitative)','S5 retrieval.json direct representations versus E_supervised_head_distance, raw versus frozen_A; same-fire excluded','src/dataset_prototype/embedding_study/transfer_runner.py'),
 ('Observed 1.9% improvement, errors, interval, sample sizes (p6)','C7; depth=1,horizon=1,parent_history_stratum=all; interval self_supervised16-linear; relative=(raw-learned)/raw','scripts/predict_fire_vase_milestone8.py; scripts/statistics_fire_vase_milestone8.py'),
 ('Six prediction cohorts (p6)','S8 secondary-prediction: depths 1/2 x horizons 1/3/7; selected figure shows one example only','scripts/predict_fire_vase_milestone8.py'),
 ('Synthetic cache medians and 31 repetitions (p7)','C9; S4 materialization median_ns, repeats; divide by 1000 for microseconds','src/dataset_prototype/embedding_study/learned_experiment.py'),
 ('Observed 4096 fires / 31023 answers, fixed and batch timing (p7)','C10; S8 lifecycle-workload; seconds to milliseconds; common B sidecar; no physical I/O','scripts/lifecycle_fire_vase_milestone8.py'),
 ('17.85 / 22.31 MB numeric storage (p7)','C11; decimal MB = bytes/1e6; float32 learned versus float64 state, excludes common lineage/source','scripts/lifecycle_fire_vase_milestone8.py'),
 ('Primary native cost/error dominance; modeled reuse (pp1,7,8)','S8 lifecycle-workload and lifecycle-reuse-scenarios; same request bundle; timing is warm local arithmetic','scripts/lifecycle_fire_vase_milestone8.py'),
 ('Full-rank PCA and metrics (p5)','S8 methods; run script uses orthonormal covariance eigenvectors; multidimensional distance differs from scalar property distance','scripts/run_fire_vase_milestone8.py'),
 ('Generated raster baseline ordering (p2)','S0 first-benchmarks; derived diagnostics, not ecological labels','reports/embedding_utility/run_first_benchmarks.py'),
]
for claim,source,script in claims:manifest.append('| '+claim+' | '+source+' | '+script+' |')
manifest+=['','## Interpretation and correction notes','','- The current secondary-prediction CSV gives depth-one raw nonlinear MSE **0.18218174883115382**. Older manuscript results prose gives approximately 0.18596. This report uses the current CSV; historical files are unchanged.','- The paired table uses `self_supervised16-linear`, while the prediction table uses `self_supervised-16-linear`; the builder selects the exact respective keys.','- PCA rank-13 inverse MSE is numerical roundtrip error. The PCA + ridge value in Figure 3 is a separate fitted-head estimate. Neither restores information discarded before state construction.','- Full-rank orthogonal PCA does not itself distort retained standardized Euclidean geometry. The scalar native relevance rubric differs from the multivariate metric.','- No error bars were invented. Timing medians have no retained intervals. Synthetic transfer intervals and observed prediction intervals are conditional on fitted models. The report does not infer significance or equivalence from them.','- Figure 4 shows the retained coordinate intervals; head uncertainty bars are unavailable, not zero.','- M8 complete-answer caching is a Python dictionary gather, whereas cached-native state is a vectorized gather. Their measured ordering is implementation-specific. M4 and M8 caching timings are separate workloads.','- All 10 pages are synthesis of repository experiments. No native wildfire imagery/geometry or independently licensed media is reproduced; new aggregate plots and conceptual diagrams are repository-authored. Underlying data rights and publication scope remain separate.','','## Layout validation','','Ten pages required and checked by pypdf. Each page has a programmatically checked content boundary above the footer. Page render inspection is recorded in report_validation.json.','']
(OUT/'source_manifest.md').write_text('\n'.join(manifest))
(OUT/'report_layout.json').write_text(json.dumps(layout,indent=2)+'\n')
print('Built',pdf,'pages',len(reader.pages),'content bottoms',layout)
