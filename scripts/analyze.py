import argparse,json
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def save(output):
    plt.tight_layout(); plt.savefig(output/"analysis.png",dpi=150); plt.close()
def analyze(d):
    need=['id','neighbourhood_group','room_type','price']
    d=d[need].copy(); d['price']=pd.to_numeric(d.price,errors='coerce')
    if d.id.isna().any() or d.id.duplicated().any(): raise ValueError('duplicate/missing listing IDs')
    valid=d.price.notna() & (d.price>0)
    g=d.groupby('neighbourhood_group').size()
    p=d[valid].groupby('neighbourhood_group').price.agg(['count','mean','median']).round(2)
    return {'listing_rows':len(d),'positive_known_price_rows':int(valid.sum()),'borough_counts':g.to_dict(),'price_by_borough':p.to_dict('index'),'room_type_counts':d.room_type.value_counts().to_dict()}
def plot(s,output):
    pd.Series(s['borough_counts']).sort_values().plot.barh(color='#287b8e',title='NYC listing records by borough')
    plt.xlabel('Listing records'); save(output)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--input",default="data/listings.csv");p.add_argument("--output",default="outputs");a=p.parse_args()
    out=Path(a.output);out.mkdir(parents=True,exist_ok=True)
    result=analyze(pd.read_csv(a.input))
    (out/"summary.json").write_text(json.dumps(result,indent=2,ensure_ascii=False),encoding="utf-8")
    plot(result,out)
    print(json.dumps(result,indent=2))
