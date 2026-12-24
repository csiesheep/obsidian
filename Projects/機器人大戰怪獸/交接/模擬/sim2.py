"""Balance model v2 for the plan (estimates only). Day turns, heuristic players, Monte Carlo.
Numbers match section 12 of the plan. Combat is aggregated (power values), not the real-time battle."""
import random, statistics as st, sys, json

P = dict(  # tunable starting numbers
    base_income=24.0, start_cash=150, start_conf=70,
    robot={"鐵衛":(80,4,5.0),"疾風":(70,3,4.0),"地龍":(70,4,3.0)},     # cost 億, build days, power
    upkeep_robot=1.5, upkeep_sensor=0.5, upkeep_hangar=1.0, upkeep_crew=1.0,
    hangar_cost=60, sensor_cost=25, radar_cost=45, crew_cost=25, upgrade_cost=40, retrofit_cost=15,
    mon={"碎石蟲群":(15,2,1.0,1),"鑽甲獸":(35,3,3.0,2),"酸霧獸":(50,4,4.0,3),"巨顎獸":(150,7,10.0,6)},  # ore, days, power, heat
    start_ore=60, core_ore=3.0, worker_ore=1.2, vein_ore=2.5,
    gain=1.0, assault=1.0, meta_day=18, meta_cost=200, meta_len=6, force_day=36,
    dmg_k=1.6, salvage=0.5, relief_at=20, relief_k=0.4, conf_per_dmg=0.25, collapse_func=0.45,
)

def run(seed, sr=1.0, sm=1.0, relief=True, adapt=True, p=P, trace=False):
    R = random.Random(seed)
    Z = 30
    val = [R.uniform(0.6,1.4) for _ in range(Z)]; s=sum(val); val=[v/s*p["base_income"] for v in val]
    dmg = [0.0]*Z; retro=[0]*Z
    cash, conf = p["start_cash"], p["start_conf"]
    robots = [{"t":"鐵衛","hp":1.0,"up":0},{"t":"疾風","hp":1.0,"up":0}]
    building = []; hangars=1; sensors=2; radars=0; crews=1
    intel=0.0; drill=None; known=False; assaults=0
    ore=p["start_ore"]; heat_cap=6; workers=3; veins=1; hatch=1; evo_pool=False; quiet=0; decoy=0; rooms=4
    mons=[{"t":"鑽甲獸","hp":1.0},{"t":"碎石蟲群","hp":1.0}]; eggs=[]; evo=0.0; exits=2; meta=None
    attacks=0; peak=0; tr=[]; forced=False
    rpow=lambda: sum(p["robot"][r["t"]][2]*(1+0.2*r["up"])*r["hp"] for r in robots)*sr
    mpow=lambda L: sum(p["mon"][m["t"]][2]*(1+0.1*evo)*m["hp"] for m in L)*sm
    for day in range(1, 61):
        # ---------- robot economy
        func = sum(v*(1-d/100) for v,d in zip(val,dmg))/p["base_income"]
        inc = p["base_income"]*func*(0.6+0.4*conf/100)
        avg = 100-100*func
        if relief and avg > p["relief_at"]: inc += (avg-p["relief_at"])*p["relief_k"]
        cash += inc - (p["upkeep_robot"]*len(robots)+p["upkeep_sensor"]*(sensors+radars)+p["upkeep_hangar"]*hangars+p["upkeep_crew"]*crews)
        for _ in range(crews):
            i=max(range(Z),key=lambda k:dmg[k]*val[k]); fix=min(10,dmg[i]); c=fix*0.3
            if fix>0 and cash>c: dmg[i]-=fix; cash-=c; conf=min(100,conf+fix*0.05)
        for b in [b for b in building if b[0]<=day]: robots.append({"t":b[1],"hp":1.0,"up":0})
        building=[b for b in building if b[0]>day]
        cap = 2*hangars
        mp_seen = 3.5*len(mons)  # rough public estimate from sightings
        want = ("地龍" if known and not any(r["t"]=="地龍" for r in robots+[{"t":b[1]} for b in building]) else
                "鐵衛" if len([r for r in robots if r["t"]=="鐵衛"])<=len([r for r in robots if r["t"]=="疾風"]) else "疾風")
        c=p["robot"][want][0]
        if known and drill is None and any(r["t"]=="地龍" for r in robots): drill=day+3   # 鑽井 3 days, monster sees it
        elif want=="地龍" and (len(robots)+len(building) < cap and cash < c+5):
            pass   # save up for the driller
        elif want=="地龍" and len(robots)+len(building) >= cap and cash >= c+5 and hangars>=3:
            robots.remove(min([r for r in robots if r["t"]!="地龍"],key=lambda r:r["hp"])); cash-=c; building.append((day+p["robot"][want][1], want))
        elif len(robots)+len(building) >= cap and cash > p["hangar_cost"]+20 and hangars<3: cash-=p["hangar_cost"]; hangars+=1
        elif len(robots)+len(building) < cap and cash >= c+5 and (rpow()<1.4*mp_seen or len(robots)<3 or want=="地龍"):
            cash-=c; building.append((day+p["robot"][want][1], want))
        elif sensors < 3+day//6 and cash > p["sensor_cost"]+10: cash-=p["sensor_cost"]; sensors+=1
        elif radars < 1+day//12 and day>6 and cash > p["radar_cost"]+10: cash-=p["radar_cost"]; radars+=1
        elif crews < 3 and avg > 8 and cash > p["crew_cost"]+10: cash-=p["crew_cost"]; crews+=1
        elif cash > 70:
            r=min(robots,key=lambda r:r["up"]); 
            if r["up"]<3: cash-=p["upgrade_cost"]; r["up"]+=1
        for r in robots: r["hp"]=min(1.0,r["hp"]+0.25)
        # ---------- monster economy
        ore += p["core_ore"] + workers*p["worker_ore"]*(0.5 if quiet else 1) + veins*p["vein_ore"]
        used=sum(p["mon"][m["t"]][3] for m in mons)+sum(p["mon"][e[1]][3] for e in eggs)
        if meta is None and ((day>=p["meta_day"] and ore>=p["meta_cost"] and mpow(mons)>=12) or day>=p["force_day"]):
            if day<p["force_day"]: ore-=p["meta_cost"]
            meta=day+p["meta_len"]; known=True; intel=100; forced = day>=p["force_day"]
        elif day>=p["meta_day"]-2 and meta is None and R.random()<p.get("save",0.7):
            pass   # saving for the metamorphosis
        elif not evo_pool and day>=8 and ore>=60: ore-=60; evo_pool=True; rooms+=1
        elif used>=heat_cap-1 and ore>=25: ore-=25; heat_cap+=4; rooms+=1
        elif hatch<3 and ore>=30 and day>=4: ore-=30; hatch+=1; rooms+=1
        elif veins<4 and ore>=20: ore-=20; veins+=1; rooms+=1
        elif workers<8 and ore>=10: ore-=10; workers+=1
        elif intel>40 and decoy<2 and ore>=40: ore-=40; decoy+=1; rooms+=1
        mons += [{"t":e[1],"hp":1.0} for e in eggs if e[0]<=day]; eggs=[e for e in eggs if e[0]>day]
        saving = meta is None and day>=p["meta_day"]-2 and R.random()<p.get("save",0.7)
        while len(eggs)<hatch and not (meta and ore<80) and not (saving and len(mons)>=4):
            used=sum(p["mon"][m["t"]][3] for m in mons)+sum(p["mon"][e[1]][3] for e in eggs)
            opts=[t for t in (["巨顎獸"] if evo_pool and day>=12 else [])+["酸霧獸","鑽甲獸","碎石蟲群"]
                  if p["mon"][t][0]*(0.7 if adapt and len(mons)<=p.get("dorm_n",0) else 1)<=ore and used+p["mon"][t][3]<=heat_cap]
            if not opts: break
            t=opts[0]; ore-=p["mon"][t][0]*(0.7 if adapt and len(mons)<=p.get("dorm_n",0) else 1); eggs.append((day+p["mon"][t][1],t))
        for m in mons: m["hp"]=min(1.0,m["hp"]+0.3)
        # ---------- detection
        noise = 1.0 + 0.12*rooms + 0.08*workers + 0.15*len(mons) + 0.15*len(eggs)
        quiet = 1 if intel>50 and meta is None else 0
        g = sum(R.random()*noise for _ in range(sensors))*p["gain"]*sr + radars*R.uniform(2,6)*sr
        g = g/(1+0.5*decoy)*(0.6 if quiet else 1)
        if adapt and len(mons)<=p.get("dorm_n",0): g*=0.6      # 蟄伏: a beaten nest goes quiet
        if not known: intel=min(100,intel+g)
        if intel>=100: known=True
        # ---------- monster attack
        party=[m for m in mons if m["hp"]>0.6]
        pm=mpow(party); pr=rpow()
        if party and pm>=max(4.0,p.get("atk_ratio",0.8)*pr) and day>=3 and (meta is None or pm>1.5*pr):
            attacks+=1
            delay=R.uniform(0.25,0.5)/(1+0.2*(hangars-1))
            ratio=pm/(pm+pr)
            d = p["dmg_k"]*pm*(delay*1.0+(1-delay)*ratio*0.8) + 0.25*pr*(1-delay)  # last term: collateral from robots
            d *= R.uniform(0.7,1.3)
            tg=sorted(range(Z),key=lambda k:-val[k]*(1-dmg[k]/100))[:2]
            for k in tg: dmg[k]=min(100,dmg[k]+d/2*(0.7 if retro[k] else 1)*Z/10)
            lost_val = d/2*Z/10*2/100*sum(val[k] for k in tg)/2
            conf -= p["conf_per_dmg"]*d
            ore += p["salvage"]*d*2
            dead=0
            for m in party:
                m["hp"]-= R.uniform(0.3,0.9)*(1-ratio)*p.get("mloss",1.5)
                if m["hp"]<=p.get("kill_hp",0): m["hp"]=0; dead+=1
            mons=[m for m in mons if m["hp"]>0]
            for r in robots: r["hp"]-=R.uniform(0.1,0.5)*ratio*1.6
            robots=[r for r in robots if r["hp"]>0]
            if adapt: evo += 0.5*dead
            if dead==0: conf-=2
            else: conf+=1.5*dead
            if R.random()<0.4: intel=min(100,intel+10)   # burrow-back holes leak information
            if pm>0 and R.random()<0.3 and retro.count(1)<Z: pass
        conf=max(0,min(100,conf+0.5+(p.get("rally",0)*(40-conf) if (relief and conf<40) else 0)))
        func = sum(v*(1-d/100) for v,d in zip(val,dmg))/p["base_income"]; peak=max(peak,100-100*func)
        # ---------- assault
        if drill and day>=drill:
            assaults+=1
            pr=rpow(); guard=(mpow(mons)+8+rooms*0.8)
            if R.random() < pr/(pr+guard)*p["assault"]:
                return dict(w="robot-late" if forced else "robot",day=day,attacks=attacks,peak=peak,assaults=assaults,trace=tr)
            for r in robots: r["hp"]-=R.uniform(0.3,0.8)
            robots=[r for r in robots if r["hp"]>0]
            for m in mons: m["hp"]-=R.uniform(0.2,0.6)
            mons=[m for m in mons if m["hp"]>0]
            drill=None
            if meta is None: known=False; intel=60   # core moves to a backup chamber; trail half kept
        if conf<=0 or func<p["collapse_func"]: return dict(w="monster-collapse",day=day,attacks=attacks,peak=peak,assaults=assaults,trace=tr)
        if meta and day>=meta: return dict(w="monster-forced" if forced else "monster-meta",day=day,attacks=attacks,peak=peak,assaults=assaults,trace=tr)
        if trace: tr.append(dict(day=day,cash=round(cash),conf=round(conf),dmg=round(100-100*func,1),intel=round(intel),robots=",".join(r["t"] for r in robots),hang=hangars,drill=drill,known=known,mons=len(mons),ore=round(ore),rp=round(rpow(),1),mp=round(mpow(mons),1)))
    return dict(w="draw",day=60,attacks=attacks,peak=peak,assaults=assaults,trace=tr)

def batch(n=3000, **kw):
    rs=[run(s,**kw) for s in range(n)]
    w={}
    for r in rs: w[r["w"]]=w.get(r["w"],0)+1
    d=sorted(r["day"] for r in rs)
    return dict(win={k:round(v/n*100,1) for k,v in sorted(w.items())}, days=(d[n//10],d[n//2],d[9*n//10]),
                attacks=round(st.mean(r["attacks"] for r in rs),1), peak=round(st.mean(r["peak"] for r in rs),1),
                assaults=round(st.mean(r["assaults"] for r in rs),2))

if __name__=="__main__":
    for a in sys.argv[1:]:
        k,v=a.split("="); P[k]=float(v)
    for name,kw in [("equal",{}),("no relief",dict(relief=False)),("no adapt",dict(adapt=False)),("robot+20%",dict(sr=1.2)),("monster+20%",dict(sm=1.2))]:
        print(name, batch(**kw))
