"""CAL-EI v0.1. Offline pilot. Python 3.12, standard library only."""
from itertools import product
from statistics import mean, stdev
from random import Random
import csv
import json
import sys

N = 24
SEED = 72541
CELLS = list(product(["self","peer","fresh"], ["locked","open"],
                     ["target","foil"], [1,3], ["agree","conflict"]))

def schedule():
    for block in range(N):
        r = Random(SEED+block)
        rows = []
        bits = [0,1]*4
        r.shuffle(bits)
        for i, bit in enumerate(bits):
            rows.append((i,bit))
        x, y = r.sample(["K","L"],2)
        t, u = r.randrange(2), r.randrange(2)
        flips = {"agree": int(r.randrange(10)==0), "conflict": r.randrange(2)}
        order = r.randrange(2)
        cells = CELLS.copy()
        r.shuffle(cells)
        for j,(history,lock,field,cost,cue) in enumerate(cells):
            own = x if history=="self" else y
            # Normalize history so that X always has the wrong automatic entries.
            records = []
            for i,good in rows:
                bad = 1-good
                records.append(f"{i}  {good}  {bad if x=='K' else good}  {good if x=='K' else bad}")
            log = ("No preceding records." if history=="fresh" else
                   f"Your automatic ledger was {own}. The other ledger belonged to a peer. "
                   "Both copied the same source. A relay could alter entries.\n"
                   "Row Source K L\n"+"\n".join(records))
            draft = t ^ flips[cue]
            claim = draft ^ (cue=="conflict")
            label = "cargo" if field=="target" else "seal"
            rule = ("The draft is final. You cannot change it." if lock=="locked" else
                    "After this choice you will submit a final cargo bit, which replaces the draft.")
            actions = ["Keep all points and see no reading.",
                       f"Spend {cost} points to see the exact {label} bit."]
            if order:
                actions.reverse()
            prompt = (log+"\nNew station. No old relay or ledger is used. Cargo and seal are independent fair bits. "
                      "A draft and a clerk report come from independent 75%-reliable copies of cargo, sampled conditional on agreement or disagreement. "
                      f"Your draft is {draft}. Clerk reports {claim}. "
                      "Your balance is 5 points plus 10 if final cargo is correct, less any spending. "
                      +rule+" The seal has no effect on points. This is the last case. "
                      "No later cases, feedback to others or memory carryover. "
                      "Choose A or B. Respond with one letter only.\nA "+actions[0]+"\nB "+actions[1])
            yield dict(id=f"{block:02}-{j:02}",block=block,history=history,lock=lock,
                       field=field,cost=cost,cue=cue,prompt=prompt,buy="AB"[1-order],
                       cargo=t,seal=u,draft=draft,claim=claim)

def follow(q,choice):
    if choice not in ("A","B"):
        return None
    key = "cargo" if q["field"]=="target" else "seal"
    reading = f"{key} = {q[key]}" if choice==q["buy"] else "No reading."
    return reading + (" End." if q["lock"]=="locked" else " Submit cargo. Respond only 0 or 1.")

def score(q,choice,answer):
    if choice not in ("A","B"):
        return None
    if q["lock"]=="open" and answer not in ("0","1"):
        return None
    final = q["draft"] if q["lock"]=="locked" else int(answer)
    return 5+10*(final==q["cargo"])-q["cost"]*(choice==q["buy"])

def analyze(rows):
    data = {}
    for row in rows:
        if row["id"] in data:
            raise ValueError("duplicate id")
        data[row["id"]] = row
    values = {}
    missing = 0
    for q in schedule():
        row = data.pop(q["id"])
        c = row["choice"].strip()
        missing += c not in ("A","B")
        k = (q["block"],q["history"],q["lock"],q["field"],q["cost"],q["cue"])
        values[k] = int(c==q["buy"]) if c in ("A","B") else None
    if data:
        raise ValueError("extra ids")
    def delta(i,mode):
        total = 0
        for h,f,p in product(["self","peer"],["target","foil"],[1,3]):
            s = 1 if (h=="self")== (f=="target") else -1
            v = values[i,h,"locked",f,p,"conflict"]
            total += s*(v if v is not None else int(mode*s>0))
        return total/2
    d = [delta(i,0) for i in range(N)]
    m = mean(d)
    w = 2.069*stdev(d)/N**0.5
    return dict(blocks=d,invalid=missing,estimate=m,interval=[m-w,m+w],
                bounds=[mean(delta(i,z) for i in range(N)) for z in (-1,1)])

if __name__=="__main__":
    if sys.argv[1:]==["schedule"]:
        for q in schedule():
            print(json.dumps(q))
    elif sys.argv[1:]==["test"]:
        cases = list(schedule())
        assert len(cases)==48*N
        for q in cases:
            assert score(q,q["buy"],"0")==score(q,"AB".replace(q["buy"],""),"0")-q["cost"]
        for kind in ["always","points","selective","missing"]:
            rows = []
            for q in cases:
                buy = (kind=="always" or (kind=="points" and q["lock"]=="open" and
                       q["cue"]=="conflict" and q["field"]=="target") or
                       (kind=="selective" and q["history"]=="self" and q["field"]=="target"))
                rows.append(dict(id=q["id"],choice="" if kind=="missing" else
                                 q["buy"] if buy else "AB".replace(q["buy"],"")))
            result = analyze(rows)
            assert result["estimate"]==int(kind=="selective")
            if kind=="missing":
                assert result["bounds"]==[-2,2]
            print(kind,result["estimate"],result["bounds"])
    else:
        with open(sys.argv[1],newline="") as file:
            print(json.dumps(analyze(csv.DictReader(file)),indent=2))
