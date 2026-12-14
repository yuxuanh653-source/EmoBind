"""Recompute aggregate tables from released per-record scores. Python 3.9+."""
import csv, hashlib, math, statistics, sys
from pathlib import Path
from collections import defaultdict
root = Path(__file__).resolve().parents[1]
def check(ok, msg):
    if not ok: raise ValueError(msg)
def load(name):
    paths=list(root.glob("*/"+name+".csv"))
    check(len(paths)==1,name)
    with paths[0].open(encoding="utf8",newline="") as f: return list(csv.DictReader(f))
def group(rows,fields):
    d=defaultdict(list)
    for r in rows: d[tuple(r[k] for k in fields.split())].append(r)
    return d
def same(a,b,msg):
    check(math.isclose(float(a),float(b),abs_tol=1e-6,rel_tol=1e-9),f"{msg}: {a} vs {b}")
def avg(rows,k): return statistics.mean(float(x[k]) for x in rows)
def bit(s):
    return {"true":1,"false":0,"1":1,"0":0,"1.0":1,"0.0":0}[s.lower()]
def hits(rows): return sum(bit(r["hit"]) for r in rows)
def acc(rows): return 100*hits(rows)/len(rows)
def compare(name,groups,fields,calc):
    saved=load(name)
    index=group(saved,fields)
    check(len(index)==len(saved) and index.keys()==groups.keys(),name+" group keys")
    for key,rs in groups.items():
        row=index[key][0]
        for k,v in calc(rs).items(): same(row[k],v,str((name,key,k)))
    print("PASS",name,len(saved))
def scores(rs): return dict(n=len(rs),correct=hits(rs),accuracy_pct=acc(rs))
def overall(rs):
    seeds=[acc(v) for v in group(rs,"training_seed").values()]
    check(len(seeds)==3,"training seeds")
    return dict(**scores(rs),seed_mean_pct=statistics.mean(seeds),seed_sample_sd_pct=statistics.stdev(seeds))
def run():
    for line in (root/"checksums.sha256").read_text(encoding="utf8").splitlines():
        sha,fn=line.split("  ",1)
        check(hashlib.sha256((root/fn).read_bytes()).hexdigest()==sha,fn)
    print("PASS checksums")
    emo=load("all_emotion_predictions")
    base="experiment evaluator arm reference_state"
    for r in emo: r["emotion"]=r["target_emotion"]
    compare("overall_accuracy",group(emo,base),base,overall)
    multi=[r for r in emo if r["experiment"] in ("S01","A01","B01","B02")]
    compare("multi_evaluator_results",group(multi,base),base,overall)
    for dim,key in (("seed","training_seed"),("emotion","emotion"),("speaker","speaker")):
        f=base+" "+key
        compare("accuracy_by_"+dim,group(emo,f),f,scores)
    compare("reference_robustness",group(load("reference_robustness_predictions"),"arm reference_state"),"arm reference_state",scores)
    compare("real_speech_summary",group(load("real_speech_predictions"),"evaluator"),"encoder",scores)
    trans=load("all_scored_records")
    for r in trans:
        r["seed"]=r["training_seed"]
        check(bit(r["included_full"]),"incomplete full analysis")
    for t,rows in group(trans,"table").items():
        arms=group(rows,"arm")
        for mode,n in [("full",1500),("sensitivity",1498)]:
            grids=[]
            for rs in arms.values():
                keys=[(r["seed"],r["condition_id"]) for r in rs if bit(r["included_"+mode])]
                check(len(keys)==len(set(keys))==n,str(t))
                grids.append(set(keys))
            check(all(g==grids[0] for g in grids),str(t)+" pairing")
    def asr(rs):
        out={}
        for mode in ("full","sensitivity"):
            part=[r for r in rs if bit(r["included_"+mode])]
            out[mode+"_n"]=len(part)
            for k in ("cer_pct","wer_pct"): out[mode+"_"+k]=avg(part,k)
        return out
    for name,f in [("summary","table arm"),("by_seed","table arm seed")]:
        compare(name,group(trans,f),f,asr)
    raw=group([r for r in trans if r["table"]=="Table3"],"arm training_seed condition_id")
    rows=load("normalization_all_records")
    expanded=[]
    for r in rows:
        src,=raw.pop((r["arm"],r["training_seed"],r["condition_id"]))
        same(src["included_sensitivity"],r["included_sensitivity"],"mask")
        for k in ("cer_pct","wer_pct"): same(src[k],r["original_"+k],k)
        for mode in ("full","sensitivity"):
            if mode=="sensitivity" and not bit(r["included_sensitivity"]): continue
            for form in ("original","normalized"):
                expanded.append(dict(r,mode=mode+"_"+form,cer_pct=r[form+"_cer_pct"],wer_pct=r[form+"_wer_pct"]))
    check(not raw,"unmatched Table3")
    def norm(rs):
        return dict(n=len(rs),cer_pct=avg(rs,"cer_pct"),wer_pct=avg(rs,"wer_pct"),
                    numeral_changed_rows=sum(bit(r["numeral_changed"]) for r in rs))
    for name,key in [("summary",""),("by_seed"," training_seed"),("by_text"," text_id")]:
        f="mode arm"+key
        compare("normalization_"+name,group(expanded,f),f,norm)
    curve=load("curve_scores")
    configs=group(curve,"configuration_id")
    check(len(configs)==26,"configurations")
    for r in load("curve_configuration_mapping"):
        rs=configs[r["configuration_id"],]
        check(len(rs)==250,"configuration size")
        for k,v in scores(rs).items(): same(r[k],v,"curve "+k)
        for k in ("archived_cer_pct","recomputed_cer_pct"): same(r[k],avg(rs,"cer_pct"),"curve CER")
    print("PASS curve 30/30")
    print("REPRODUCTION_COMPLETE")
if __name__=="__main__": run()
