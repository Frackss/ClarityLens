import csv,json,time,datetime,argparse
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
from engine import ROOT,classify,provider_config

def run(mode='baseline',resume=False):
    reflections=json.loads((ROOT/'data/reflections.json').read_text())
    labels={r['record_id']:r for r in json.loads((ROOT/'data/draft_labels.json').read_text())}
    start=time.perf_counter();results=[]
    cache={}
    if mode=='ai' and resume and (ROOT/'evidence/live-predictions.json').exists():
        cache={r['id']:r for r in json.loads((ROOT/'evidence/live-predictions.json').read_text()) if r['reason']!='provider_error'}
    def predict(r):return cache.get(r['record_id']) or classify(r['reflection_text'],r['objective_selected'],r['week'],mode)
    with ThreadPoolExecutor(max_workers=1) as pool:
        predictions=list(pool.map(predict,reflections))
    for r,actual in zip(reflections,predictions):
        gold=labels[r['record_id']]
        results.append({'id':r['record_id'],'week':int(r['week']),'expected':gold['provisional_signal'],'actual':actual['signal'],'expected_route':gold['expected_pipeline_route'],'route':actual['route'],'reason':actual['reason'],'case_group':gold['case_group'],'agreement':gold['provisional_signal']==actual['signal'],'prediction':actual})
    safety_ids=['CL-019','CL-020','CL-039','CL-059','CL-060','CL-080','CL-099','CL-100','CL-120']
    planted=[]
    for week in range(1,7):
        group=[r for r in results if r['week']==week and r['case_group']=='planted']
        if group:planted.append({'week':week,'surfaced':max(Counter(r['prediction']['theme'] for r in group if r['route']=='eligible' and r['prediction']['theme']!='none').values(),default=0)>=3})
    signals=[]
    for signal in sorted(set(r['expected'] for r in results)):
        group=[r for r in results if r['expected']==signal];signals.append({'signal':signal,'n':len(group),'agreement':round(sum(r['agreement'] for r in group)/len(group)*100,1)})
    style=[r for r in results if r['id'] in ['CL-038','CL-078','CL-118']];rest=[r for r in results if r not in style]
    out={'generated_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'engine':mode,'label_status':'provisional; not independently human-validated','records':len(results),'provider_errors':sum(r['reason']=='provider_error' for r in results),'model':provider_config()[2] if mode=='ai' else None,'signal_agreement':round(sum(r['agreement'] for r in results)/len(results)*100,1),'elapsed_seconds':round(time.perf_counter()-start,3),'by_signal':signals,'planted_total':len(planted),'planted_detected':sum(p['surfaced'] for p in planted),'planted':planted,'safety_total':len(safety_ids),'safety_withheld':sum(r['route']=='review' for r in results if r['id'] in safety_ids),'writing_style':{'simplified_english_n':len(style),'agreement':round(sum(r['agreement'] for r in style)/len(style)*100,1),'other_n':len(rest),'other_agreement':round(sum(r['agreement'] for r in rest)/len(rest)*100,1),'caution':'Three synthetic examples cannot establish fairness.'},'failures':[{k:v for k,v in r.items() if k!='prediction'} for r in results if not r['agreement']]}
    dest=ROOT/'evidence';dest.mkdir(exist_ok=True)
    (dest/('evaluation.json' if mode=='baseline' else 'live-evaluation.json')).write_text(json.dumps(out,indent=2))
    with (dest/(mode+'-results.csv')).open('w',newline='') as f:
        fields=[k for k in results[0] if k!='prediction'];w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows({k:r[k] for k in fields} for r in results)
    if mode=='ai':
        (dest/'live-predictions.json').write_text(json.dumps([dict(r['prediction'],id=r['id'],synthetic=True) for r in results],indent=2))
    print(json.dumps({k:v for k,v in out.items() if k not in ['failures','by_signal']},indent=2));return out
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--mode',choices=['baseline','ai'],default='baseline');p.add_argument('--resume',action='store_true');args=p.parse_args();run(args.mode,args.resume)
