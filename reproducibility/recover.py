"""MetaboGuard recovery, reconstructed from recorded methods and outputs.
Not the original lost notebook. Do not use for clinical decisions.
Run from the extracted recovery package directory. Public NHANES only.
"""
from pathlib import Path
import hashlib, io, json, platform, sys, shutil, zipfile, importlib.util
import numpy as np
import pandas as pd
import requests
import pyreadstat
import statsmodels.api as sm
from scipy.special import expit, logit
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, average_precision_score, log_loss

ROOT=Path(__file__).resolve().parent
DEV_HASH='25260f18d2acb117f28eee7a3c9744d6a9afd0dd274497f252a22f2cb10a801e'
VAL_HASH='e320b8fd0803602b8fc47dfb3c534aa757e5a42c8dae7fab80e9eae2aa29d37b'
OLD_PROTOCOL='950154955b10452da786cd305fc20467ff2ebb1f9e58511a89f95718a4969ab0'
FREEZE_COLUMNS=['SEQN','RIDAGEYR','RIAGENDR','RIDRETH3','RIDEXPRG','INDFMPIR','BMXWT','BMXHT','BMXBMI','BMXWAIST','BMXHIP','BMDSTATS','BMIWT','BMIHT','BMIWAIST','BMIHIP','DIQ010','DIQ050','DIQ070','DIQ160','MEDICATION_UNCERTAIN','FAST_WEIGHT','SDMVSTRA','SDMVPSU','LBXGLU','OUTCOME']
CORE=['RIDAGEYR','RIAGENDR','BMXBMI','BMXWAIST']
TRANSFORMS={'RIDAGEYR':[50.,10.],'RIAGENDR':[1.,1.],'BMXBMI':[25.,5.],'BMXWAIST':[90.,10.]}
SPEC={'M0_age_sex_shared':(CORE[:2],False,False),'M0_age_sex_available':(CORE[:2],True,False),'M1_age_sex_bmi_shared':(CORE[:3],False,False),'M1_age_sex_bmi_available':(CORE[:3],True,False),'M2_age_sex_waist_shared':(CORE[:2]+CORE[3:],False,False),'M2_age_sex_waist_available':(CORE[:2]+CORE[3:],True,False),'M3_full_core_shared':(CORE,False,False),'M3_ridge_shared':(CORE,False,True)}
MAP={'M0':'M0_age_sex_shared','M1':'M1_age_sex_bmi_shared','M2':'M2_age_sex_waist_shared','M3':'M3_full_core_shared'}
POLICIES=['Complete_input_only','Mean_imputation','Shared_fallback','Guarded_fallback']
CAPS=[.1,.2,.3]
SOURCE={ 'P_DEMO':(2017,15560,29,2033),'P_BMX':(2017,14300,22,0),'P_DIQ':(2017,14986,28,960),'P_GLU':(2017,5090,4,614),'DEMO_L':(2021,11933,27,3383),'BMX_L':(2021,8860,22,0),'DIQ_L':(2021,11744,9,0),'GLU_L':(2021,3996,4,635)}
# Only the two full original source hashes available from prior records.
KNOWN_SOURCE={'P_GLU':'91b83c46fb4707c431838159135e93693a0572bce54074f5a890f0ee104732b3','GLU_L':'70f773ab37e3d8485341f32137e280e05b9279e5fe9b6f0362e4052d8fe9a201'}
OUT=ROOT/'recovery_audit'; OUT.mkdir(exist_ok=True)
CHECKS=[]

def sha(b): return hashlib.sha256(b).hexdigest()
def write_json(path,obj): path.parent.mkdir(parents=True,exist_ok=True); path.write_text(json.dumps(obj,indent=2,allow_nan=False),encoding='utf-8')
def check(name, actual, expected, atol=5.1e-6):
    actual=float(actual); expected=float(expected); ok=np.isfinite(actual) and abs(actual-expected)<=atol
    CHECKS.append(dict(check=name,actual=actual,recorded=expected,tolerance=atol,passed=bool(ok)))
    if not ok: print(f'MISMATCH | {name} | {actual:.12g} vs {expected:.12g}',flush=True)
    return ok

def gate(label):
    pd.DataFrame(CHECKS).to_csv(OUT/'numeric_comparisons.csv',index=False)
    bad=[x for x in CHECKS if not x['passed']]
    if bad: raise AssertionError(f'{label}: {len(bad)} comparisons failed; see recovery_audit/numeric_comparisons.csv. No release generated.')
    print(f'PASS | {label} | {len(CHECKS)} cumulative numerical comparisons',flush=True)

def cohort_hash8(df):
    return sha(df[FREEZE_COLUMNS].sort_values('SEQN').to_csv(index=False,float_format='%.17g',na_rep='NA',lineterminator='\n').encode())

def recover_sources():
    audit=[]; result={}; cache=ROOT/'private_nhanes_cache'; cache.mkdir(exist_ok=True)
    for name,(year,n,k,z) in SOURCE.items():
        url=f'https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/{year}/DataFiles/{name}.xpt'
        path=cache/f'{name}.xpt'
        if not path.exists():
            r=requests.get(url,timeout=90); r.raise_for_status(); b=r.content
            assert b.startswith(b'HEADER RECORD'),f'{name}: response is not a SAS transport file'
            path.write_bytes(b)
        b=path.read_bytes(); digest=sha(b)
        if name in KNOWN_SOURCE:
            assert digest==KNOWN_SOURCE[name],f'{name}: original source hash differs; stop and investigate.'
        # Independent decoder comparison, retaining ReadStat's exact zeros.
        a=pd.read_sas(io.BytesIO(b),format='xport')
        d,meta=pyreadstat.read_xport(str(path),encoding='WINDOWS-1252')
        assert d.shape==a.shape==(n,k), (name,d.shape,a.shape)
        assert list(a.columns)==list(d.columns),name
        av=a.to_numpy(dtype=float); dv=d.to_numpy(dtype=float)
        sentinel=5.397605346934028e-79
        zeros=(av==sentinel)&(dv==0)
        assert int(zeros.sum())==z,(name,int(zeros.sum()),z)
        assert np.array_equal(np.isnan(av),np.isnan(dv)),name
        av=av.copy(); av[zeros]=0
        assert np.array_equal(av==0,dv==0),name
        np.testing.assert_allclose(av,dv,rtol=1e-12,atol=0,equal_nan=True)
        assert d.SEQN.notna().all() and d.SEQN.is_unique
        result[name]=d
        audit.append(dict(file=name,url=url,sha256=digest,original_full_hash_available=name in KNOWN_SOURCE,rows=n,columns=k,zero_corrections=z))
        pd.DataFrame(audit).to_csv(OUT/'source_audit.csv',index=False)
        print(f'PASS | {name} | {n} rows | {z} zero corrections',flush=True)
    return result

def cohort(ds,names,wname,expected_flow,expected_hash):
    d=ds[names[0]].copy()
    for name in names[1:]:
        assert set(ds[name].SEQN)<=set(d.SEQN),name
        d=d.merge(ds[name],on='SEQN',how='left',validate='one_to_one')
    d['FAST_WEIGHT']=d[wname]
    flow=[len(d)]
    def keep(mask):
        nonlocal d
        d=d.loc[mask].copy(); flow.append(len(d))
    keep(d.RIDAGEYR.ge(20)); keep(d.RIAGENDR.isin([1,2])); keep(d.FAST_WEIGHT.gt(0)&np.isfinite(d.FAST_WEIGHT)); keep(d.LBXGLU.gt(0)&np.isfinite(d.LBXGLU)); keep(d.DIQ010.isin([1,2,3])); keep(d.DIQ010.isin([2,3])); keep(~(d.DIQ050.eq(1)|d.DIQ070.eq(1)))
    keep(~d.RIDEXPRG.eq(1)&(~(d.RIAGENDR.eq(2)&d.RIDAGEYR.between(20,44))|d.RIDEXPRG.eq(2)))
    keep(d.SDMVSTRA.notna()&d.SDMVPSU.notna())
    assert flow==expected_flow,(flow,expected_flow)
    d['MEDICATION_UNCERTAIN']=d.DIQ050.isin([7,9])|d.DIQ070.isin([7,9])|((d.DIQ010.isin([1,3])|d.DIQ160.eq(1))&d.DIQ070.isna())
    d['OUTCOME']=d.LBXGLU.ge(126).astype(int)
    d=d[FREEZE_COLUMNS].sort_values('SEQN').reset_index(drop=True)
    h=cohort_hash8(d); print(f'COHORT | N={len(d)} | events={int(d.OUTCOME.sum())} | hash={h}',flush=True)
    assert h==expected_hash, f'Cohort fingerprint mismatch. Do not proceed. Observed {h}; expected {expected_hash}.'
    return d

def matrix(df,features):
    return np.column_stack([(df[k].to_numpy(float)-TRANSFORMS[k][0])/TRANSFORMS[k][1] for k in features])
def fit(train,features,ridge):
    x=matrix(train,features); y=train.OUTCOME.to_numpy(int); w=train.FAST_WEIGHT.to_numpy(float); w=w/w.mean()
    if ridge:
        m=LogisticRegression(C=1,solver='lbfgs',max_iter=2000,tol=1e-10).fit(x,y,sample_weight=w)
        a=float(m.intercept_[0]); b=m.coef_[0]
    else:
        m=sm.GLM(y,sm.add_constant(x,has_constant='add'),family=sm.families.Binomial(),freq_weights=w).fit()
        assert m.converged
        a=float(m.params[0]); b=m.params[1:]
    return {'features':list(features),'intercept':a,'coefficients':dict(zip(features,map(float,b))),'method':'ridge_logistic' if ridge else 'weighted_logistic','training_n':len(train),'training_events':int(y.sum())}
def predict_model(df,m):
    return expit(m['intercept']+matrix(df,m['features'])@np.array([m['coefficients'][k] for k in m['features']]))

def perf(y,p,w):
    y=np.asarray(y,int); p=np.asarray(p,float); w=np.asarray(w,float)
    obs=np.average(y,weights=w); pred=np.average(p,weights=w); brier=np.average((y-p)**2,weights=w); z=logit(np.clip(p,1e-12,1-1e-12)); wn=w/w.mean()
    a=sm.GLM(y,np.ones((len(y),1)),offset=z,family=sm.families.Binomial(),freq_weights=wn).fit().params[0]
    b=sm.GLM(y,sm.add_constant(z,has_constant='add'),family=sm.families.Binomial(),freq_weights=wn).fit().params[1]
    return dict(evaluation_n=len(y),events=int(y.sum()),weighted_observed_pct=100*obs,weighted_predicted_pct=100*pred,weighted_AUROC=roc_auc_score(y,p,sample_weight=w),weighted_average_precision=average_precision_score(y,p,sample_weight=w),weighted_Brier=brier,scaled_Brier=1-brier/(obs*(1-obs)),weighted_log_loss=log_loss(y,p,sample_weight=w,labels=[0,1]),calibration_intercept=a,calibration_slope=b,observed_expected_ratio=obs/pred)

def rank(p):
    idx=np.flatnonzero(np.isfinite(p)); idx=idx[np.argsort(-np.asarray(p)[idx],kind='stable')]
    if not len(idx): return idx,np.array([],int)
    s=np.asarray(p)[idx]; return idx,np.r_[0,np.flatnonzero(s[1:]!=s[:-1])+1]
def allocate(r,y,w,c):
    idx,starts=r; selected=positive=0.
    if len(idx):
        gw=np.add.reduceat(w[idx],starts); ge=np.add.reduceat(w[idx]*y[idx],starts); prev=np.r_[0.,np.cumsum(gw)[:-1]]
        fraction=np.clip(np.divide(c*w.sum()-prev,gw,out=np.zeros_like(gw),where=gw>0),0,1)
        selected=np.dot(gw,fraction); positive=np.dot(ge,fraction)
    return selected,positive

def event(r,y,w,c=.2): return 100*allocate(r,y,w,c)[1]/np.dot(w,y)
def metrics(y,p,w,c):
    mask=np.isfinite(p); yy=y[mask]; pp=p[mask]; ww=w[mask]
    selected,pos=allocate(rank(p),y,w,c)
    return dict(predictions_n=int(mask.sum()),weighted_coverage_pct=100*ww.sum()/w.sum(),AUROC=roc_auc_score(yy,pp,sample_weight=ww),Brier=np.average((yy-pp)**2,weights=ww),event_capture_pct=100*pos/np.dot(w,y),testing_yield_pct=100*pos/selected if selected else np.nan,events_without_score_pct=100*np.dot(w[~mask],y[~mask])/np.dot(w,y),actual_testing_pct=100*selected/w.sum(),tests_per_positive_outcome=selected/pos if pos else np.nan)

def policy(df,shared,means):
    bmi=df.BMXBMI.notna(); waist=df.BMXWAIST.notna(); both=bmi&waist; neither=~bmi&~waist
    p=pd.DataFrame(np.nan,index=df.index,columns=POLICIES)
    p.loc[both,'Complete_input_only']=predict_model(df.loc[both],shared['M3'])
    p['Mean_imputation']=predict_model(df.fillna(means),shared['M3'])
    for name,mask in [('M3',both),('M1',bmi&~waist),('M2',~bmi&waist),('M0',neither)]:
        if mask.any(): p.loc[mask,'Shared_fallback']=predict_model(df.loc[mask],shared[name])
    p['Guarded_fallback']=p.Shared_fallback.mask(neither)
    assert p.Shared_fallback.notna().all() and p.Mean_imputation.notna().all()
    assert p.Complete_input_only.notna().equals(both) and p.Guarded_fallback.isna().equals(neither)
    return p

def perturb(df,z):
    a=df.copy(); a.BMXWT+=z[:,0]*5; a.BMXHT+=z[:,1]*3; a.BMXWAIST+=z[:,2]*6
    assert (a[['BMXWT','BMXHT','BMXWAIST']]>0).all().all()
    a.BMXBMI=(a.BMXWT/(a.BMXHT/100)**2).round(1)
    return a

def scenario(df,state,rate,draw):
    z,order,pattern=draw; a=df.copy() if state=='Clean' else perturb(df,z)
    pos=order[:round(rate*len(a))]; idx=a.index.to_numpy()[pos]; pat=pattern[pos]
    a.loc[idx[(pat==0)|(pat==2)],['BMXWT','BMXHT','BMXBMI']]=np.nan
    a.loc[idx[(pat==1)|(pat==2)],'BMXWAIST']=np.nan
    assert a[['BMXBMI','BMXWAIST']].isna().any(axis=1).sum()==len(pos)
    return a

def read_table(file,start,end):
    lines=(ROOT/'recorded'/file).read_text().splitlines(); i=next(i for i,x in enumerate(lines) if x.strip()==start); j=next((j for j in range(i+1,len(lines)) if lines[j].strip()==end),len(lines)); return [x.strip().split() for x in lines[i+1:j] if x.strip() and not x.startswith('=')]

def main():
    print('METABOGUARD RECOVERY | PUBLIC NHANES ONLY',flush=True)
    print('Python',platform.python_version(),'pandas',pd.__version__,'numpy',np.__version__,'pyreadstat',pyreadstat.__version__,flush=True)
    ds=recover_sources()
    dev=cohort(ds,['P_DEMO','P_BMX','P_DIQ','P_GLU'],'WTSAFPRP',[15560,9232,9232,3801,3801,3799,3176,3125,3080,3080],DEV_HASH)
    val=cohort(ds,['DEMO_L','BMX_L','DIQ_L','GLU_L'],'WTSAF2YR',[11933,7809,7809,2958,2958,2958,2549,2505,2477,2477],VAL_HASH)
    assert (len(dev),int(dev.OUTCOME.sum()),len(val),int(val.OUTCOME.sum()))==(3080,166,2477,109)
    assert not set(dev.SEQN)&set(val.SEQN)
    d=dev.dropna(subset=CORE); v=val.dropna(subset=CORE)
    assert (len(d),int(d.OUTCOME.sum()),len(v),int(v.OUTCOME.sum()))==(2962,158,2390,103)
    assert (int(dev.MEDICATION_UNCERTAIN.sum()),int(val.MEDICATION_UNCERTAIN.sum()))==(2,1)
    print('PASS | Both original cohort fingerprints',flush=True)
    write_json(OUT/'cohort_fingerprints.json',{'2017-2020':cohort_hash8(dev),'2021-2023':cohort_hash8(val)})
    # Refit using development only; recovered model is not claimed byte-identical.
    models={k:fit(dev.dropna(subset=f) if avail else d,f,ridge) for k,(f,avail,ridge) in SPEC.items()}
    for row in read_table('milestone04.md','MODEL_COEFFICIENTS','TRAINING_AUDIT'):
        if len(row)!=4 or row[0] not in models: continue
        m=models[row[0]]; actual=m['intercept'] if row[1]=='Intercept' else m['coefficients'][row[1]]
        check('coefficient '+row[0]+' '+row[1],actual,float(row[2]))
    assert len(CHECKS)==32,len(CHECKS)
    gate('Recovered model coefficients match recorded precision')
    m4=ROOT/'metaboguard_milestone04'; m4.mkdir(exist_ok=True); model_path8=m4/'baseline_models.json'
    write_json(model_path8,{'model_version':'reconstructed-v0.1.0','development_fingerprint':DEV_HASH,'transformations':TRANSFORMS,'models':models,'clinical_use':False,'temporal_validation_completed':False,'provenance':'Reconstructed from recorded methods; original serialized bytes unavailable.'})
    model_hash8=sha(model_path8.read_bytes()); shared8={k:models[n] for k,n in MAP.items()}; means8={k:float(np.average(d[k],weights=d.FAST_WEIGHT)) for k in CORE[2:]}
    oof=pd.DataFrame(index=d.index,columns=SPEC,dtype=float)
    for stratum in sorted(dev.SDMVSTRA.unique()):
        train=dev.loc[dev.SDMVSTRA.ne(stratum)]; test=d.loc[d.SDMVSTRA.eq(stratum)]; common=train.dropna(subset=CORE)
        for name,(f,avail,ridge) in SPEC.items(): oof.loc[test.index,name]=predict_model(test,fit(train.dropna(subset=f) if avail else common,f,ridge))
    assert oof.notna().all().all()
    for row in read_table('milestone04.md','POOLED OUT-OF-FOLD PERFORMANCE','INTERNAL_PERFORMANCE'):
        if row[0] not in SPEC: continue
        p=perf(d.OUTCOME,oof[row[0]],d.FAST_WEIGHT)
        for key,idx in [('weighted_AUROC',5),('weighted_average_precision',6),('weighted_Brier',7),('calibration_intercept',10),('calibration_slope',11)]: check('OOF '+row[0]+' '+key,p[key],float(row[idx]))
    gate('Development cross-validation reproduces recorded metrics')
    m8=ROOT/'metaboguard_milestone08'; m8.mkdir(exist_ok=True)
    # This is a reconstructed protocol record, never a claim of prospective registration.
    protocol={'status':'Reconstructed from historical locked evaluation; original file missing','historical_protocol_sha256':OLD_PROTOCOL,'development_fingerprint':DEV_HASH,'validation_fingerprint':VAL_HASH,'frozen_model_sha256':model_hash8,'primary_candidate':'Shared_fallback','primary_comparator':'Mean_imputation','primary_stress_scenario':{'missingness':.5,'measurement_error':'Higher_joint_random','testing_capacity':.2},'simulation_seed':20261217,'bootstrap_seed':20261218,'simulation_repeats':20,'bootstrap_replicates':500,'capacities':CAPS,'missing_rates':[0.,.3,.5],'measurement_error_sd':[5.,3.,6.],'means':means8,'recalibration':False,'clinical_use':False}
    write_json(m8/'locked_protocol.json',protocol); protocol_hash8=sha((m8/'locked_protocol.json').read_bytes())
    y=v.OUTCOME.to_numpy(int); w=v.FAST_WEIGHT.to_numpy(float); baseline=pd.DataFrame([dict(model=k,**perf(y,predict_model(v,m),w)) for k,m in models.items()]); baseline.to_csv(m8/'temporal_baseline_performance.csv',index=False)
    for row in read_table('milestone08.md','INDEPENDENT BASELINE PERFORMANCE','TEMPORAL NATURAL MISSINGNESS — 20% CAPACITY'):
        if row[0] not in models: continue
        r=baseline.set_index('model').loc[row[0]]
        for key,idx in [('weighted_observed_pct',3),('weighted_predicted_pct',4),('weighted_AUROC',5),('weighted_average_precision',6),('weighted_Brier',7),('calibration_intercept',10),('calibration_slope',11),('observed_expected_ratio',12)]: check('temporal '+row[0]+' '+key,r[key],float(row[idx]))
    gate('Independent baseline metrics reproduce recorded precision')
    natural=policy(val,shared8,means8); yn=val.OUTCOME.to_numpy(int); wn=val.FAST_WEIGHT.to_numpy(float)
    nat=pd.DataFrame([dict(policy=k,testing_capacity_pct=100*c,**metrics(yn,natural[k].to_numpy(),wn,c)) for k in POLICIES for c in CAPS]); nat.to_csv(m8/'temporal_natural_missingness.csv',index=False)
    for row in read_table('milestone08.md','TEMPORAL NATURAL MISSINGNESS — 20% CAPACITY','TEMPORAL JOINT ROBUSTNESS — 20% CAPACITY'):
        if row[0] not in POLICIES: continue
        r=nat[nat.testing_capacity_pct.eq(20)].set_index('policy').loc[row[0]]
        for key,idx in [('predictions_n',1),('weighted_coverage_pct',2),('AUROC',3),('Brier',4),('event_capture_pct',5),('testing_yield_pct',6),('events_without_score_pct',7)]: check('natural '+row[0]+' '+key,r[key],float(row[idx]),atol=5.1e-5 if idx==7 else 5.1e-6)
    gate('Natural missingness results')
    rng=np.random.default_rng(20261217); draws=[(rng.normal(size=(len(v),3)),rng.permutation(len(v)),rng.integers(0,3,size=len(v))) for _ in range(20)]
    rows=[]; severe=[]
    for state in ['Clean','Higher_joint_random']:
        for rate in [0.,.3,.5]:
            for repeat in range(1 if state=='Clean' and rate==0 else 20):
                ps=policy(scenario(v,state,rate,draws[repeat]),shared8,means8)
                if state=='Higher_joint_random' and rate==.5: severe.append({k:rank(ps[k].to_numpy()) for k in POLICIES})
                for k in POLICIES:
                    for c in CAPS: rows.append(dict(error_state=state,missing_rate=rate,repeat=repeat+1,policy=k,testing_capacity_pct=100*c,**metrics(y,ps[k].to_numpy(),w,c)))
            print(f'PASS | Replayed {state} / missingness {rate:.0%}',flush=True)
    joint=pd.DataFrame(rows); assert len(joint)==1212; joint.to_csv(m8/'temporal_joint_results.csv',index=False)
    summary=joint.groupby(['error_state','missing_rate','policy','testing_capacity_pct'],as_index=False).agg(repetitions=('repeat','count'),weighted_coverage_pct=('weighted_coverage_pct','mean'),mean_AUROC=('AUROC','mean'),mean_Brier=('Brier','mean'),mean_event_capture_pct=('event_capture_pct','mean'),simulation_sd_event_capture=('event_capture_pct','std'),mean_testing_yield_pct=('testing_yield_pct','mean'),mean_events_without_score_pct=('events_without_score_pct','mean'),mean_actual_testing_pct=('actual_testing_pct','mean'))
    summary.to_csv(m8/'temporal_joint_summary.csv',index=False)
    for row in read_table('milestone08.md','TEMPORAL JOINT ROBUSTNESS — 20% CAPACITY','TEMPORAL PAIRED POLICY COMPARISONS'):
        if row[0] not in ['Clean','Higher_joint_random']: continue
        r=summary.set_index(['error_state','missing_rate','policy','testing_capacity_pct']).loc[(row[0],float(row[1]),row[2],20.)]
        for key,idx in [('weighted_coverage_pct',5),('mean_AUROC',6),('mean_Brier',7),('mean_event_capture_pct',8),('mean_testing_yield_pct',10),('mean_events_without_score_pct',11)]: check('joint '+str(row[:3])+' '+key,r[key],float(row[idx]))
    gate('Temporal stress results')
    sysrows=[]
    for error in [-6.,0.,6.]:
        a=v.copy(); a.BMXWAIST+=error
        for k in ['M1','M2','M3']: sysrows.append(dict(model=k,waist_error_cm=error,**perf(y,predict_model(a,shared8[k]),w)))
    systematic=pd.DataFrame(sysrows); systematic.to_csv(m8/'temporal_systematic_calibration.csv',index=False)
    for row in read_table('milestone08.md','SYSTEMATIC WAIST ERROR — CALIBRATION','SURVEY-AWARE BOOTSTRAP INTERVALS'):
        if row[0] not in ['M1','M2','M3']: continue
        r=systematic.set_index(['model','waist_error_cm']).loc[(row[0],float(row[1]))]
        for key,idx in [('weighted_AUROC',2),('weighted_Brier',3),('calibration_intercept',4),('calibration_slope',5)]: check('systematic '+str(row[:2])+' '+key,r[key],float(row[idx]))
    gate('Systematic calibration results')
    # Reproduce the stratified rescaled PSU bootstrap; conditional on recovered models and fixed draws.
    support=ds['DEMO_L'][['SEQN','SDMVSTRA','SDMVPSU']].merge(ds['GLU_L'][['SEQN','WTSAF2YR']],on='SEQN',validate='one_to_one').query('WTSAF2YR > 0')
    assert len(support)==3361; groups=support.groupby('SDMVSTRA').SDMVPSU.nunique(); assert len(groups)==15 and groups.eq(2).all()
    assert set(map(tuple,support[['SDMVSTRA','SDMVPSU']].drop_duplicates().to_numpy()))==set(map(tuple,v[['SDMVSTRA','SDMVPSU']].drop_duplicates().to_numpy()))
    strata=[]; st=v.SDMVSTRA.to_numpy(); pu=v.SDMVPSU.to_numpy()
    for s,g in v.groupby('SDMVSTRA',sort=True): strata.append((np.flatnonzero(st==s),np.sort(g.SDMVPSU.unique())))
    clean=predict_model(v,shared8['M3']); bm=['weighted_AUROC','weighted_Brier','calibration_intercept','calibration_slope','observed_expected_ratio']
    def estimate(weights):
        cs={k:float(np.mean([event(r[k],y,weights) for r in severe])) for k in POLICIES}; a,b,c,e=[cs[k] for k in ['Shared_fallback','Mean_imputation','Complete_input_only','Guarded_fallback']]
        mask=weights>0; f=perf(y[mask],clean[mask],weights[mask]); return dict(fallback_capture_pct=a,imputation_capture_pct=b,complete_capture_pct=c,guarded_capture_pct=e,fallback_vs_imputation_pp=a-b,fallback_vs_complete_pp=a-c,guarded_vs_unrestricted_pp=e-a,**{'M3_'+k:f[k] for k in bm})
    point=estimate(w); brng=np.random.default_rng(20261218); reps=[]
    for b in range(1,501):
        mult=np.zeros(len(v))
        for ix,psus in strata: chosen=brng.choice(psus); mult[ix[pu[ix]==chosen]]=2
        est=estimate(w*mult); assert np.isfinite(list(est.values())).all(); reps.append(dict(replicate=b,**est))
        if b%100==0: print(f'PASS | Bootstrap {b}/500',flush=True)
    boot=pd.DataFrame(reps); boot.to_csv(m8/'survey_bootstrap_estimates.csv',index=False)
    ci=pd.DataFrame([dict(metric=k,estimate=x,bootstrap_se=boot[k].std(ddof=1),lower_95=boot[k].quantile(.025),upper_95=boot[k].quantile(.975),valid_replicates=500) for k,x in point.items()]); ci.to_csv(m8/'survey_bootstrap_confidence_intervals.csv',index=False)
    for row in read_table('milestone08.md','SURVEY-AWARE BOOTSTRAP INTERVALS','MEDICATION SENSITIVITY'):
        if row[0] not in point: continue
        r=ci.set_index('metric').loc[row[0]]
        for key,idx in [('estimate',1),('bootstrap_se',2),('lower_95',3),('upper_95',4),('valid_replicates',5)]: check('bootstrap '+row[0]+' '+key,r[key],float(row[idx]))
    gate('All recorded bootstrap intervals reproduced')
    # Reference benchmarking (post hoc, no additional fitting).
    m9=ROOT/'metaboguard_milestone09'; m9.mkdir(exist_ok=True); ref=[]
    for cycle,df in [('2017-2020',d),('2021-2023',v)]:
        yy=df.OUTCOME.to_numpy(int); ww=df.FAST_WEIGHT.to_numpy(float); scores={'Random_selection':np.ones(len(df)),'Age':df.RIDAGEYR.to_numpy(),'BMI':df.BMXBMI.to_numpy(),'Waist_circumference':df.BMXWAIST.to_numpy(),'Waist_to_height_ratio':(df.BMXWAIST/df.BMXHT).to_numpy()}
        scores.update({k:oof[n].to_numpy() if cycle=='2017-2020' else predict_model(df,shared8[k]) for k,n in MAP.items()})
        for k,p in scores.items():
            for cap in CAPS:
                selected,pos=allocate(rank(p),yy,ww,cap)
                ref.append(dict(cycle=cycle,method=k,evaluation_n=len(df),events=int(yy.sum()),testing_capacity_pct=100*cap,weighted_AUROC=roc_auc_score(yy,p,sample_weight=ww),weighted_average_precision=average_precision_score(yy,p,sample_weight=ww),event_capture_pct=100*pos/np.dot(yy,ww),testing_yield_pct=100*pos/selected,tests_per_positive_outcome=selected/pos))
    ref=pd.DataFrame(ref); ref.to_csv(m9/'reference_benchmarking.csv',index=False); ref.query('testing_capacity_pct == 20').to_csv(m9/'primary_capacity_benchmarks.csv',index=False)
    expected={'2017-2020':{'Random_selection':(.5,20.),'Age':(.68592,40.18139),'BMI':(.72160,49.26016),'Waist_circumference':(.75271,46.41448),'Waist_to_height_ratio':(.75491,48.82684),'M0':(.67179,35.64290),'M1':(.77227,52.96622),'M2':(.77388,54.51150),'M3':(.77428,53.59838)},'2021-2023':{'Random_selection':(.5,20.),'Age':(.67968,38.58527),'BMI':(.71797,48.79777),'Waist_circumference':(.75401,51.99719),'Waist_to_height_ratio':(.76834,50.86010),'M0':(.68561,36.59339),'M1':(.79288,54.04226),'M2':(.79519,57.99278),'M3':(.79790,56.64589)}}
    for cycle,vals in expected.items():
        for k,(auc,capture) in vals.items():
            r=ref.query('testing_capacity_pct == 20').set_index(['cycle','method']).loc[(cycle,k)]; check(cycle+' '+k+' AUROC',r.weighted_AUROC,auc); check(cycle+' '+k+' capture',r.event_capture_pct,capture)
    gate('Recorded reference benchmarks')
    assert cohort_hash8(dev)==DEV_HASH and cohort_hash8(val)==VAL_HASH
    write_json(OUT/'recovery_provenance.json',{'original_model_bytes_recovered':False,'original_protocol_bytes_recovered':False,'historical_protocol_sha256':OLD_PROTOCOL,'reconstructed_model_sha256':model_hash8,'reconstructed_protocol_sha256':protocol_hash8,'numeric_comparisons':len(CHECKS),'both_cohort_hashes_match':True,'original_source_hashes_available':list(KNOWN_SOURCE),'status':'Reproduced selected recorded results to displayed precision; not byte-identical original pipeline. Milestones 05–07 historical logs retained, not rerun.','clinical_use':False})
    # Integrate using the preserved builder, with explicit reconstructed provenance.
    import os
    os.chdir(ROOT)
    spec=importlib.util.spec_from_file_location('mg_builder',ROOT/'MetaboGuard_Offline_Builder.py'); module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    ns={'frozen_cohorts':{'2017-2020':dev,'2021-2023':val},'cohort_hash8':cohort_hash8,'shared8':shared8,'predict_model':predict_model,'means8':means8,'model_path8':model_path8,'model_hash8':model_hash8,'protocol_hash8':protocol_hash8}
    release=module.main(ns)
    # Keep raw public data and participant-level predictions out of backup.
    backup=ROOT.parent/'MetaboGuard_recovered_backup.zip'
    allowed=[ROOT/'recover.py',ROOT/'README.txt',ROOT/'MetaboGuard_Offline_Builder.py',release]
    for folder in [ROOT/'recorded',OUT,m4,m8,m9]: allowed.extend(p for p in folder.rglob('*') if p.is_file())
    with zipfile.ZipFile(backup,'w',zipfile.ZIP_DEFLATED) as z:
        for p in allowed: z.write(p,p.relative_to(ROOT))
    print('RECOVERY PASSED | Backup:',backup,flush=True)
    print('Browser/offline verification and release review remain pending. Do not publish yet.',flush=True)
    return backup

if __name__=='__main__': main()
