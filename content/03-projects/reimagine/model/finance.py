"""Synthetic deterministic annual cash proxy, not a corporate business case."""
import json, math
from pathlib import Path

def calculate(option, years, rate):
    if not math.isfinite(rate) or rate <= -1: raise ValueError('invalid discount rate')
    if len(option['change_cash_m']) != len(years): raise ValueError('spend horizon mismatch')
    for key in ('initial_loss','churn'):
        if not 0 <= option[key] <= 1: raise ValueError(key)
    for key in ('opening_clients','gross_growth','revenue_per_client','variable_per_client','fixed_cost_m'):
        if not math.isfinite(option[key]) or option[key] < 0: raise ValueError(key)
    if any(not math.isfinite(x) or x < 0 for x in option['change_cash_m']): raise ValueError('change cash')
    clients=option['opening_clients']*(1-option['initial_loss']); rows=[]
    for i,year in enumerate(years):
        closing=clients*(1+option['gross_growth']-option['churn']); avg=(clients+closing)/2
        revenue=avg*option['revenue_per_client']/1e6
        run=avg*option['variable_per_client']/1e6+option['fixed_cost_m']
        change=option['change_cash_m'][i]; net=revenue-run-change
        rows.append(dict(year=year,closing_clients=closing,revenue_m=revenue,run_cost_m=run,change_m=change,net_m=net,cost_per_client=run*1e6/avg if avg else None))
        clients=closing
    return dict(id=option['id'],gate=option['gate'],rows=rows,npv_m=sum(r['net_m']/(1+rate)**(i+1) for i,r in enumerate(rows)))

def compare(data):
    results=[calculate(o,data['years'],data['discount_rate']) for o in data['options']]
    if sorted(x['id'] for x in results)!=['O1','O2','O3','O4','O5']: raise ValueError('five unique options required')
    base=next(x for x in results if x['id']=='O5')
    for result in results:
        differences=[r['net_m']-b['net_m'] for r,b in zip(result['rows'],base['rows'])]
        investment=sum(r['change_m']-b['change_m'] for r,b in zip(result['rows'],base['rows']))
        cumulative=[sum(differences[:i+1]) for i in range(len(differences))]
        result['incremental_npv_m']=result['npv_m']-base['npv_m']
        result['incremental_roi']=sum(differences)/investment if investment>0 else None
        result['payback_year']=next((r['year'] for i,r in enumerate(result['rows']) if investment>0 and all(x>=0 for x in cumulative[i:])),None)
    return results

if __name__=='__main__':
    data=json.loads(Path(__file__).with_name('synthetic.json').read_text())
    print(json.dumps({'classification':data['classification'],'results':compare(data)},indent=2))
