"""Build MetaboGuard v0.1.0 release candidate inside the existing Colab notebook.
Run via exec(compile(...), globals()) after Milestone 09. No restricted data.
"""
import hashlib, json, math, pathlib, shutil, subprocess, zipfile, tempfile
import numpy as np
import pandas as pd

VERSION = '0.1.0-rc1'
FIELDS = {'age':'RIDAGEYR','sex':'RIAGENDR','bmi':'BMXBMI','waist':'BMXWAIST'}
REFERENCE = {'age':50.,'sex':1.,'bmi':25.,'waist':90.}
STEPS = {'age':10.,'sex':1.,'bmi':5.,'waist':10.}
FEATURES = {'M0':['age','sex'],'M1':['age','sex','bmi'],'M2':['age','sex','waist'],'M3':['age','sex','bmi','waist']}
POLICIES = ['Complete_input_only','Mean_imputation','Shared_fallback','Guarded_fallback']
DEV_HASH='25260f18d2acb117f28eee7a3c9744d6a9afd0dd274497f252a22f2cb10a801e'
VAL_HASH='e320b8fd0803602b8fc47dfb3c534aa757e5a42c8dae7fab80e9eae2aa29d37b'

def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def logit(p): return np.log(p)-np.log1p(-p)
def frame(d): return pd.DataFrame([{FIELDS[k]:v for k,v in d.items()}])
def scalar(predict, d, model): return float(np.asarray(predict(frame(d), model))[0])
def portable(model, df):
    eta=np.full(len(df),model['intercept'],dtype=float)
    for k,b in model['coefficients'].items(): eta += b*(df[FIELDS[k]].to_numpy()-REFERENCE[k])/STEPS[k]
    return 1/(1+np.exp(-eta))

def export_model(predict, original, key):
    # Re-express the frozen affine logit at known reference points. No estimation on outcomes.
    a=float(logit(scalar(predict,REFERENCE,original)))
    b={}
    for k in FEATURES[key]:
        d=REFERENCE.copy(); d[k]+=STEPS[k]
        b[k]=float(logit(scalar(predict,d,original))-a)
    return {'intercept':a,'coefficients':b,'features':FEATURES[key]}

def clean_records(df, columns):
    df=df.loc[:,columns].copy()
    if len(df)>100: raise ValueError('Unexpected number of aggregate rows')
    return json.loads(df.to_json(orient='records',double_precision=12))

def build(ns, root):
    for k in ('frozen_cohorts','cohort_hash8','shared8','predict_model','means8','model_path8','model_hash8','protocol_hash8'):
        assert k in ns, f'Missing {k}: run in the original Milestone 08/09 notebook.'
    cohorts=ns['frozen_cohorts']; predict=ns['predict_model']; originals=ns['shared8']
    assert ns['cohort_hash8'](cohorts['2017-2020'])==DEV_HASH
    assert ns['cohort_hash8'](cohorts['2021-2023'])==VAL_HASH
    model_path=pathlib.Path(ns['model_path8']); assert sha(model_path)==ns['model_hash8']
    protocol_path=pathlib.Path('metaboguard_milestone08/locked_protocol.json'); assert sha(protocol_path)==ns['protocol_hash8']
    payload=json.loads(model_path.read_text()); assert payload['development_fingerprint']==DEV_HASH
    # Use the original serialized shared models, not mutable replacements.
    mapping={'M0':'M0_age_sex_shared','M1':'M1_age_sex_bmi_shared','M2':'M2_age_sex_waist_shared','M3':'M3_full_core_shared'}
    for k,v in mapping.items(): assert originals[k]==payload['models'][v], f'Frozen model mismatch: {k}'
    models={k:export_model(predict, originals[k],k) for k in FEATURES}
    equivalence=[]
    for cycle,df in cohorts.items():
        if cycle not in ('2017-2020','2021-2023'): continue
        for k,m in models.items():
            sample=df.dropna(subset=[FIELDS[f] for f in m['features']]); expected=np.asarray(predict(sample, originals[k])); actual=portable(m,sample)
            np.testing.assert_allclose(actual,expected,rtol=1e-10,atol=1e-12)
            equivalence.append({'cycle':cycle,'model':k,'n':len(sample),'max_abs_difference':float(np.max(np.abs(actual-expected)))})
    print('PASS | Frozen model equivalence on both cohorts (8 comparisons)')
    means={'bmi':float(ns['means8']['BMXBMI']),'waist':float(ns['means8']['BMXWAIST'])}
    common=cohorts['2017-2020'].dropna(subset=list(FIELDS.values()))
    for k in means: np.testing.assert_allclose(means[k],np.average(common[FIELDS[k]],weights=common['FAST_WEIGHT']),rtol=1e-12)
    ranges={k:[float(common[v].min()),float(common[v].max())] for k,v in FIELDS.items() if k!='sex'}
    config={'version':VERSION,'reference':REFERENCE,'steps':STEPS,'models':models,'means':means,'development_ranges':ranges,'source_model_sha256':ns['model_hash8'],'protocol_sha256':ns['protocol_hash8'],'development_sha256':DEV_HASH,'validation_sha256':VAL_HASH,'clinical_use':False,'geographic_validation':'Not performed; Uganda access pending'}
    # Only approved, fixed aggregate tables from the NHANES analysis directories.
    base=pathlib.Path('metaboguard_milestone08'); ref=pathlib.Path('metaboguard_milestone09')
    tables={
      'baseline':clean_records(pd.read_csv(base/'temporal_baseline_performance.csv'),['model','evaluation_n','events','weighted_observed_pct','weighted_predicted_pct','weighted_AUROC','weighted_Brier','calibration_intercept','calibration_slope']),
      'natural':clean_records(pd.read_csv(base/'temporal_natural_missingness.csv').query('testing_capacity_pct == 20'),['policy','predictions_n','weighted_coverage_pct','AUROC','event_capture_pct','testing_yield_pct','events_without_score_pct']),
      'stress':clean_records(pd.read_csv(base/'temporal_joint_summary.csv').query('testing_capacity_pct == 20'),['error_state','missing_rate','policy','repetitions','weighted_coverage_pct','mean_AUROC','mean_event_capture_pct','mean_testing_yield_pct','mean_events_without_score_pct']),
      'intervals':clean_records(pd.read_csv(base/'survey_bootstrap_confidence_intervals.csv'),['metric','estimate','lower_95','upper_95','valid_replicates']),
      'benchmarks':clean_records(pd.read_csv(ref/'primary_capacity_benchmarks.csv'),['cycle','method','evaluation_n','events','weighted_AUROC','event_capture_pct','testing_yield_pct','tests_per_positive_outcome']),
      'systematic':clean_records(pd.read_csv(base/'temporal_systematic_calibration.csv'),['model','waist_error_cm','weighted_AUROC','calibration_intercept','calibration_slope'])}
    for key,n in {'baseline':8,'natural':4,'stress':24,'intervals':12,'benchmarks':18,'systematic':9}.items(): assert len(tables[key])==n,(key,len(tables[key]))
    # Cross-check reported primary result against its locked interval table.
    ci=next(r for r in tables['intervals'] if r['metric']=='fallback_vs_imputation_pp')
    np.testing.assert_allclose([ci['estimate'],ci['lower_95'],ci['upper_95']],[1.61192,-.54243,4.60175],atol=5.1e-6,rtol=0)
    # Synthetic fixtures only, including missingness and rounding.
    cases=[]
    for age in (20,50,80):
      for sex in (1,2):
       for bmi,waist in ((25.,90.),(32.,None),(None,105.),(None,None),(19.,70.)):
        x={'age':age,'sex':sex,'bmi':bmi,'waist':waist}; route='M3' if bmi is not None and waist is not None else 'M1' if bmi is not None else 'M2' if waist is not None else 'M0'
        m3=scalar(predict,{**x,'bmi':means['bmi'] if bmi is None else bmi,'waist':means['waist'] if waist is None else waist}, originals['M3'])
        p=scalar(predict,x, originals[route]); cases.append({'input':x,'route':route,'expected':{'Complete_input_only':p if route=='M3' else None,'Mean_imputation':m3,'Shared_fallback':p,'Guarded_fallback':p if route!='M0' else None}})
    root.mkdir(parents=True,exist_ok=True)
    def write(name,obj): (root/name).write_text(json.dumps(obj,indent=2,allow_nan=False)+'\n',encoding='utf-8')
    write('model.json',config); write('evidence.json',tables); write('synthetic_test_vectors.json',cases); write('model_equivalence.json',equivalence)
    html=HTML.replace('__CONFIG__',json.dumps(config,allow_nan=False).replace('<','\\u003c')).replace('__EVIDENCE__',json.dumps(tables,allow_nan=False).replace('<','\\u003c')).replace('__ENGINE__',ENGINE)
    (root/'index.html').write_text(html,encoding='utf-8')
    (root/'test_engine.cjs').write_text(TEST,encoding='utf-8')
    (root/'README.md').write_text(README,encoding='utf-8')
    node=shutil.which('node'); test_status='NOT RUN: Node unavailable. Run node test_engine.cjs before release.'
    if node:
        p=subprocess.run([node,'test_engine.cjs'],cwd=root,capture_output=True,text=True,check=True); print(p.stdout); test_status=p.stdout.strip()
    (root/'verification.txt').write_text('Python frozen-model equivalence: PASS (8 comparisons)\n'+test_status+'\nBrowser interaction / offline smoke test: PENDING manual check\n',encoding='utf-8')
    (root/'SHA256SUMS.txt').write_text(''.join(f'{sha(p)}  {p.name}\n' for p in sorted(root.iterdir()) if p.is_file() and p.name!='SHA256SUMS.txt'),encoding='utf-8')
    print('PASS | Aggregate evidence and synthetic fixtures only')
    return root

ENGINE=r'''const MG = (() => {
  const policies=['Complete_input_only','Mean_imputation','Shared_fallback','Guarded_fallback'];
  const labels={Complete_input_only:'Complete input only',Mean_imputation:'Mean imputation',Shared_fallback:'Unrestricted fallback',Guarded_fallback:'Guarded fallback'};
  function validate(x){
    if(!Number.isFinite(x.age)||x.age<20||x.age>80||!Number.isInteger(x.age)) throw Error('Enter an integer age from 20 to 80 (80 represents 80+).');
    if(![1,2].includes(x.sex)) throw Error('Select a recorded NHANES sex category.');
    for(const k of ['bmi','waist']) if(x[k]!==null && (!Number.isFinite(x[k])||x[k]<=0)) throw Error(k+' must be a positive finite number or blank.');
  }
  function score(config,key,x){const m=config.models[key];let z=m.intercept;for(const k of m.features){if(!Number.isFinite(x[k]))throw Error('Missing '+k);z+=m.coefficients[k]*(x[k]-config.reference[k])/config.steps[k];}return z>=0?1/(1+Math.exp(-z)):Math.exp(z)/(1+Math.exp(z));}
  function predict(config,x){validate(x);const route=x.bmi!==null?(x.waist!==null?'M3':'M1'):(x.waist!==null?'M2':'M0');const p=score(config,route,x);const filled={...x,bmi:x.bmi??config.means.bmi,waist:x.waist??config.means.waist};return {route,values:{Complete_input_only:route==='M3'?p:null,Mean_imputation:score(config,'M3',filled),Shared_fallback:p,Guarded_fallback:route==='M0'?null:p},warnings:Object.keys(config.development_ranges).filter(k=>x[k]!==null&&(x[k]<config.development_ranges[k][0]||x[k]>config.development_ranges[k][1]))};}
  function bmi(weight,height){if(!Number.isFinite(weight)||!Number.isFinite(height)||weight<=0||height<=0)throw Error('Weight and height must remain positive.');const raw=weight/(height/100)**2; if(!Number.isFinite(raw)||raw<=0)throw Error('BMI is outside numerical limits.');return Math.round(raw*10)/10;}
  return {policies,labels,validate,score,predict,bmi};
})();'''

HTML=r'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'none'; img-src data:; base-uri 'none'; form-action 'none'"><title>MetaboGuard | Research workspace</title><style>
:root{color-scheme:light;--ink:#192b35;--muted:#526670;--teal:#076e68;--line:#d4e1e2;--paper:#f3f7f7}*{box-sizing:border-box}body{margin:0;font:15px/1.55 system-ui,sans-serif;color:var(--ink);background:var(--paper)}header{background:#113e44;color:white;padding:32px max(20px,calc((100vw - 1100px)/2))}header h1{font-size:34px;letter-spacing:-1px;margin:0}header p{margin:6px 0 0;color:#d7e9e9}main{max-width:1100px;margin:auto;padding:22px}nav{display:flex;gap:8px;flex-wrap:wrap;margin:12px 0 18px}button{font:inherit;border:1px solid var(--teal);background:white;color:var(--teal);border-radius:6px;padding:9px 14px;cursor:pointer}button[aria-selected=true],button.primary{background:var(--teal);color:white}button:focus-visible,input:focus-visible,select:focus-visible{outline:3px solid #d49843;outline-offset:2px}section.panel{background:white;border:1px solid var(--line);border-radius:10px;padding:22px;margin-bottom:18px}h2{font-size:22px;margin:0 0 8px}h3{font-size:17px;margin:20px 0 8px}.notice{border-left:4px solid #ae772c;background:#fff6e6;padding:12px 15px;margin:0 0 16px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px}label{display:block;font-weight:600;font-size:14px}input,select{width:100%;padding:9px;border:1px solid #9fb2b7;border-radius:5px;font:inherit;margin-top:5px;background:#fff}small,.muted{color:var(--muted)}.out{margin-top:16px;padding:14px;border:1px solid var(--line);border-radius:8px;background:#f5f9f8}.scroll{overflow:auto}table{border-collapse:collapse;width:100%;font-size:13px;white-space:nowrap}th,td{padding:8px 10px;border-bottom:1px solid var(--line);text-align:left}th{background:#e7f0f0}td:not(:first-child){font-variant-numeric:tabular-nums}footer{max-width:1100px;margin:auto;padding:0 22px 30px;color:var(--muted)}.error{color:#9d2419;font-weight:600}.metric{border:1px solid var(--line);padding:12px;border-radius:8px}.metric strong{display:block;font-size:22px;color:var(--teal)}[hidden]{display:none!important}@media(max-width:500px){main{padding:12px}section.panel{padding:15px}header h1{font-size:28px}}
</style></head><body><header><h1>MetaboGuard</h1><p>Measurement robustness and screening-method research · v0.1.0-rc1 · offline</p></header><main><div class="notice"><strong>Research demonstration only.</strong> Use synthetic scenarios, not personal or patient information. Estimates concern a single diabetes-range fasting glucose measurement in the eligible US NHANES population, not a confirmed diagnosis. No individual testing recommendation, clinical threshold or geographic validation is provided.</div>
<nav aria-label="Workspace modules" role="tablist"><button role="tab" id="tab-engine" aria-controls="engine" aria-selected="true" data-panel="engine">Model routing</button><button role="tab" id="tab-lab" aria-controls="lab" aria-selected="false" data-panel="lab">Measurement lab</button><button role="tab" id="tab-evidence" aria-controls="evidence" aria-selected="false" data-panel="evidence">Evidence</button><button role="tab" id="tab-methods" aria-controls="methods" aria-selected="false" data-panel="methods">Methods &amp; limits</button></nav>
<section class="panel" id="engine" role="tabpanel" aria-labelledby="tab-engine"><h2>Model routing</h2><p>Change the synthetic input or leave BMI and waist blank to compare the four frozen policies. No risk categories or referral advice are produced.</p><div class="grid"><label>Age (80 = 80+)<input id="age" type="number" min="20" max="80" step="1" value="50"></label><label>Recorded sex category<select id="sex"><option value="1">Male (1)</option><option value="2">Female (2)</option></select></label><label>BMI (kg/m²; optional)<input id="bmi" type="number" min="0.1" step="any" value="25"></label><label>Waist (cm; optional)<input id="waist" type="number" min="0.1" step="any" value="90"></label></div><p><button class="primary" id="run">Compare policies</button> <button id="reset">Reset synthetic example</button></p><div class="out" id="result" aria-live="polite"></div></section>
<section class="panel" id="lab" role="tabpanel" aria-labelledby="tab-lab" hidden><h2>Measurement-error laboratory</h2><p>Apply signed, hypothetical measurement errors to a synthetic complete input. BMI is recomputed from weight and height and rounded to one decimal. These errors are not estimates of field measurement accuracy.</p><div class="grid"><label>Age<input id="la" type="number" value="50"></label><label>Recorded sex<select id="ls"><option value="1">Male (1)</option><option value="2">Female (2)</option></select></label><label>Weight (kg)<input id="lw" type="number" value="75"></label><label>Height (cm)<input id="lh" type="number" value="170"></label><label>Waist (cm)<input id="lc" type="number" value="90"></label><label>Weight error (kg)<input id="ew" type="number" value="5"></label><label>Height error (cm)<input id="eh" type="number" value="3"></label><label>Waist error (cm)<input id="ec" type="number" value="6"></label></div><p><button class="primary" id="simulate">Compare original and perturbed</button></p><div class="out" id="labresult" aria-live="polite"></div></section>
<section class="panel" id="evidence" role="tabpanel" aria-labelledby="tab-evidence" hidden><h2>Independent temporal evaluation</h2><p>US NHANES 2017–March 2020 development (3,080; 166 events) and August 2021–August 2023 validation (2,477; 109 events). Complete-core validation: 2,390; 103 events.</p><div class="grid"><div class="metric"><strong>0.7979</strong>M3 validation AUROC</div><div class="metric"><strong>+1.61 pp</strong>Primary contrast; CI includes zero</div><div class="metric"><strong>+12.18 pp</strong>Secondary contrast vs complete-only</div></div><p class="muted">Severe scenario: 50% randomly masked records, joint simulated errors (SD 5 kg, 3 cm, 6 cm), 20% weighted testing budget. Primary comparison: fallback vs mean imputation, inconclusive. Secondary results are not a clinical benefit claim. Intervals are approximate, conditional on frozen models and fixed simulation draws (500 stratified PSU bootstrap replicates).</p><div id="tables"></div></section>
<section class="panel" id="methods" role="tabpanel" aria-labelledby="tab-methods" hidden><h2>Methods and limitations</h2><p>M0: age and sex; M1: age, sex and BMI; M2: age, sex and waist; M3: all four. Shared models were developed in the complete-core sample. Fallback uses the most complete available model. Guarded fallback abstains when both anthropometric measures are missing; abstention is not a negative test. Mean imputation uses development-only weighted means.</p><p>The model estimates the probability of fasting glucose ≥126 mg/dL among eligible adults aged ≥20 without previously reported diabetes (borderline responses retained), not incident or confirmed diabetes. Known pregnancy and affirmative diabetes medication use were excluded under the study rules. Age 80 is top-coded. The model has not been validated for African populations, clinical use, or individual care. The available NHANES sex categories are a limitation of the original model. Simulation missingness and measurement-error magnitudes are hypothetical. Reference benchmarks are post hoc, not full established diabetes scores. The models were not recalibrated on the validation cohort.</p><p>Evidence: NHANES public use DEMO, BMX, DIQ and GLU files for both cycles. Source documentation: <a href="https://wwwn.cdc.gov/nchs/nhanes/" rel="noreferrer">CDC NHANES</a> (external; not needed offline). Uganda STEPS access pending; no Uganda data included. No network requests, input storage, analytics or server dependencies. Closing/reloading clears entered values.</p><p>Frozen model SHA-256: <code id="hash" style="overflow-wrap:anywhere"></code></p></section></main><footer>MetaboGuard research prototype · NHANES aggregate evidence · Release candidate, not clinical software</footer>
<script id="engine-code">__ENGINE__</script><script>
'use strict';const config=__CONFIG__;const evidence=__EVIDENCE__;const $=id=>document.getElementById(id);const val=id=>$(id).value.trim()===''?null:Number($(id).value);const pct=x=>x===null?'Withheld':(100*x).toFixed(2)+'%';const fmt=(v,k)=>v===null?'—':typeof v==='number'?(Number.isInteger(v)?String(v):v.toFixed(k.includes('AUROC')||k.includes('Brier')?5:3)):String(v);
function table(target,rows,cols){const wrap=document.createElement('div');wrap.className='scroll';const t=document.createElement('table');const head=t.createTHead().insertRow();for(const [key,label] of cols){const th=document.createElement('th');th.scope='col';th.textContent=label;head.append(th);}const body=t.createTBody();for(const r of rows){const tr=body.insertRow();for(const [key,label] of cols){const td=tr.insertCell();td.textContent=fmt(r[key]??null,key);}}wrap.append(t);target.append(wrap);}
function message(el,text,klass=''){const p=document.createElement('p');p.textContent=text;p.className=klass;el.append(p);}
function run(){const el=$('result');el.replaceChildren();try{const x={age:val('age'),sex:val('sex'),bmi:val('bmi'),waist:val('waist')};const r=MG.predict(config,x);message(el,'Unrestricted fallback route: '+r.route);table(el,MG.policies.map(k=>({policy:MG.labels[k],estimate:pct(r.values[k])})),[['policy','Policy'],['estimate','Model estimate']]);if(r.warnings.length)message(el,'Outside observed complete-core development range: '+r.warnings.join(', ')+'. Extrapolation; interpret with caution.','error');}catch(e){message(el,e.message,'error');}}
function sim(){const el=$('labresult');el.replaceChildren();try{const ids=['la','ls','lw','lh','lc','ew','eh','ec'];if(ids.some(k=>val(k)===null||!Number.isFinite(val(k))))throw Error('All laboratory fields must be finite numbers.');const x={age:val('la'),sex:val('ls'),bmi:MG.bmi(val('lw'),val('lh')),waist:val('lc')};const z={...x,bmi:MG.bmi(val('lw')+val('ew'),val('lh')+val('eh')),waist:x.waist+val('ec')};const a=MG.predict(config,x),b=MG.predict(config,z);message(el,`BMI: ${x.bmi.toFixed(1)} → ${z.bmi.toFixed(1)} kg/m²; waist: ${x.waist} → ${z.waist} cm.`);table(el,Object.keys(config.models).map(k=>{const p=MG.score(config,k,x),q=MG.score(config,k,z);return {model:k,original:pct(p),perturbed:pct(q),change:(100*(q-p)).toFixed(3)};}),[['model','Model'],['original','Original'],['perturbed','Perturbed'],['change','Change (pp)']]);if(a.warnings.length||b.warnings.length)message(el,'One or both scenarios extrapolate beyond observed development ranges.','error');}catch(e){message(el,e.message,'error');}}
const specs=[['Baseline performance','baseline',[['model','Model'],['weighted_AUROC','AUROC'],['weighted_Brier','Brier'],['calibration_intercept','Cal. intercept'],['calibration_slope','Cal. slope']]],['Naturally occurring missingness (20% budget)','natural',[['policy','Policy'],['weighted_coverage_pct','Coverage %'],['event_capture_pct','Event capture %'],['testing_yield_pct','Yield %']]],['Joint stress scenarios (20% budget)','stress',[['error_state','Error state'],['missing_rate','Missing fraction'],['policy','Policy'],['mean_AUROC','AUROC'],['mean_event_capture_pct','Event capture %'],['mean_events_without_score_pct','Events unscored %']]],['Approximate survey bootstrap intervals','intervals',[['metric','Metric'],['estimate','Estimate'],['lower_95','Lower 95%'],['upper_95','Upper 95%']]],['Post hoc reference benchmarks (20% budget)','benchmarks',[['cycle','Cycle'],['method','Method'],['weighted_AUROC','AUROC'],['event_capture_pct','Event capture %'],['tests_per_positive_outcome','Tests per event']]],['Systematic waist error','systematic',[['model','Model'],['waist_error_cm','Error cm'],['weighted_AUROC','AUROC'],['calibration_intercept','Cal. intercept']]]];for(const [title,key,cols] of specs){const h=document.createElement('h3');h.textContent=title;$('tables').append(h);table($('tables'),evidence[key],cols);}
const tabs=[...document.querySelectorAll('nav button')];function openTab(b){for(const q of tabs){q.setAttribute('aria-selected',String(q===b));$(q.dataset.panel).hidden=q!==b;} }for(const b of tabs){b.addEventListener('click',()=>openTab(b));b.addEventListener('keydown',e=>{if(['ArrowLeft','ArrowRight'].includes(e.key)){e.preventDefault();const n=tabs[(tabs.indexOf(b)+(e.key==='ArrowRight'?1:tabs.length-1))%tabs.length];openTab(n);n.focus();}});}$('run').addEventListener('click',run);$('reset').addEventListener('click',()=>{$('age').value=50;$('sex').value=1;$('bmi').value=25;$('waist').value=90;run();});$('simulate').addEventListener('click',sim);$('hash').textContent=config.source_model_sha256;run();sim();
</script></body></html>'''

TEST=r'''const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync('index.html','utf8'),config=JSON.parse(fs.readFileSync('model.json','utf8')),cases=JSON.parse(fs.readFileSync('synthetic_test_vectors.json','utf8'));const ctx=vm.createContext({});vm.runInContext(html.match(/<script id="engine-code">([\s\S]*?)<\/script>/)[1]+'\nthis.api=MG;',ctx);const api=ctx.api;
let n=0;for(const c of cases){const r=api.predict(config,c.input);assert.equal(r.route,c.route);for(const k of api.policies){const p=r.values[k],q=c.expected[k];if(q===null)assert.equal(p,null);else assert.ok(Math.abs(p-q)<1e-10,`${k}: ${p} != ${q}`);n++;}}
for(const x of [{age:null,sex:1,bmi:25,waist:90},{age:81,sex:1,bmi:25,waist:90},{age:50,sex:3,bmi:25,waist:90},{age:50,sex:1,bmi:0,waist:90},{age:50,sex:1,bmi:25,waist:Infinity}])assert.throws(()=>api.predict(config,x));
assert.equal(api.bmi(75,170),26);assert.throws(()=>api.bmi(75,0));const x={age:50,sex:1,bmi:25,waist:90},z={...x,waist:96};assert.equal(api.score(config,'M0',x),api.score(config,'M0',z));assert.equal(api.score(config,'M1',x),api.score(config,'M1',z));assert.notEqual(api.score(config,'M2',x),api.score(config,'M2',z));assert.ok(html.includes("connect-src 'none'"));assert.ok(!/<script\s+src=|<link\s+[^>]*href=/i.test(html));
console.log(`PASS | ${cases.length} synthetic routes; ${n} cross-language policy estimates`);console.log('PASS | Invalid inputs, BMI, negative controls, offline dependency checks');'''

README='''# MetaboGuard v0.1.0-rc1\n\nResearch software release candidate. Open `index.html` directly in a modern browser (no install, no server, no connection required). Use only synthetic inputs. The estimated outcome is a single diabetes-range fasting glucose measurement, not diagnosis or clinical guidance.\n\n## Evidence\nNHANES 2017–March 2020 development (3,080 adults; 166 events), August 2021–August 2023 temporal validation (2,477; 109 events). Primary severe-scenario contrast: unrestricted fallback vs mean imputation +1.61 percentage points (approximate 95% CI −0.54 to +4.60); inconclusive. Secondary contrast vs complete-input-only +12.18 pp (4.89 to 20.69). No clinical utility or African geographic validation established. Natural missingness favored imputation numerically in validation. Hypothetical errors and MCAR masks, cohort-level fractional weighted budget allocation, 500 conditional PSU bootstrap replicates, limited survey strata. Benchmarks are post hoc and not full established scores.\n\n## Files and verification\n- index.html: standalone workspace (all data and scripts embedded)\n- model.json: portable representation of frozen shared models, source and protocol hashes\n- evidence.json: aggregate NHANES result tables\n- synthetic_test_vectors.json: fictional inputs and Python reference predictions\n- model_equivalence.json: aggregate numerical comparisons on eligible cohort rows (no individual records)\n- test_engine.cjs: run `node test_engine.cjs` in this directory\n- verification.txt: performed checks and pending browser checks\n- SHA256SUMS.txt: file integrity hashes\n\nThe portable logit coefficients are re-expressed at fixed reference points using frozen predictions, not fitted to outcomes. No participant-level data are exported. No Uganda STEPS data are included. Raw data remain separate. Source: CDC NHANES https://wwwn.cdc.gov/nchs/nhanes/ . Before a public release, include full reproducible analysis code, model provenance, dataset citations, and license review.\n'''

def main(ns):
    base=pathlib.Path.cwd(); root=base/'MetaboGuard_v0.1.0_rc1'
    if root.exists(): raise FileExistsError(f'{root} already exists; rename it before rebuilding to avoid stale files.')
    # Build in a temporary directory so failures cannot leave a misleading release.
    with tempfile.TemporaryDirectory(dir=base) as tmp:
        staging=pathlib.Path(tmp)/root.name
        build(ns,staging)
        shutil.move(str(staging),str(root))
    archive=base/'MetaboGuard_v0.1.0_rc1.zip'
    with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
        for p in sorted(root.iterdir()): z.write(p,arcname=f'{root.name}/{p.name}')
    print('RELEASE CANDIDATE BUILT:',archive)
    print('Browser verification and public release documentation remain pending.')
    return archive

if __name__=='__main__':
    METABOGUARD_RELEASE=main(globals())
