import sim2, json, collections
sim2.P.update(base_income=30, gain=1.2, dmg_k=3.0, atk_ratio=0.7, mloss=1.2, relief_at=8, relief_k=0.6, rally=0.08, kill_hp=0.25, dorm_n=2)
out={}
for name,kw in [("equal",{}),("no relief",dict(relief=False)),("no adapt",dict(adapt=False)),("robot+20%",dict(sr=1.2)),("monster+20%",dict(sm=1.2)),("robot+40%",dict(sr=1.4)),("monster+40%",dict(sm=1.4))]:
    out[name]=sim2.batch(3000,**kw); print(name,out[name])
# what ends collapse games
c=collections.Counter()
for s in range(3000):
    r=sim2.run(s)
    if r["w"]=="monster-collapse": c["conf" if True else ""]+=0
# median trace: pick a seed whose length is the median and robot win, and one monster win
tr={}
for s in range(400):
    r=sim2.run(s,trace=True)
    if r["w"]=="robot" and 28<=r["day"]<=32 and "robot" not in tr: tr["robot"]=(s,r)
    if r["w"]=="monster-collapse" and 28<=r["day"]<=32 and "monster" not in tr: tr["monster"]=(s,r)
    if len(tr)==2: break
json.dump({k:{"seed":v[0],"w":v[1]["w"],"day":v[1]["day"],"trace":v[1]["trace"]} for k,v in tr.items()},open("traces.json","w",encoding="utf-8"),ensure_ascii=False)
json.dump(out,open("sim_results.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
