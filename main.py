import random, math
def make_series(n=180, seed=3):
    r=random.Random(seed); out=[]
    for d in range(n):
        demand=60000+8000*math.sin(d/7*2*math.pi)+r.gauss(0,1500)
        wind=max(0,12000+6000*math.sin(d/11)+r.gauss(0,2500)); solar=max(0,5000+4000*math.sin(d/30)+r.gauss(0,800))
        gas=35+5*math.sin(d/20)+r.gauss(0,2); temp=10+8*math.sin(d/60)+r.gauss(0,2)
        residual=demand-wind-solar
        price=20+residual/1200+gas*0.6+max(0,5-temp)*1.5+r.gauss(0,4)
        out.append({"day":d,"demand":demand,"wind":wind,"solar":solar,"gas":gas,"temp":temp,"residual_load":residual,"price":price})
    return out
def forecast(row): return 20+row["residual_load"]/1200+row["gas"]*0.6+max(0,5-row["temp"])*1.5
def metrics(rows):
    errs=[forecast(r)-r["price"] for r in rows]; naive=[rows[i-1]["price"]-rows[i]["price"] for i in range(1,len(rows))]
    mae=sum(abs(e) for e in errs)/len(errs); rmse=math.sqrt(sum(e*e for e in errs)/len(errs)); nmae=sum(abs(e) for e in naive)/len(naive)
    return round(mae,2),round(rmse,2),round(nmae,2)
def spikes(rows, thresh=95): return [r["day"] for r in rows if r["price"]>thresh]
if __name__=="__main__":
    s=make_series(); print("days",len(s)); print("MAE RMSE naiveMAE",metrics(s[30:])); print("spike days",spikes(s)[:10])
