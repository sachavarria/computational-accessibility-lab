"""Reproduce and verify CAL-002 public prototype, standard library only."""
import csv
from pathlib import Path
N, T = 32, 48
ROOT = Path(__file__).resolve().parents[1] / "dist/accessibility/002"
def generate():
    x = [int(i in (0,11)) for i in range(N)]
    m = [0]*N
    for t in range(T):
        for i in range(N):
            yield (t,i,x[(i-1)%N],x[i],m[i],x[(i-13)%N])
        x,m = [x[(i-1)%N]^m[i]^x[(i-13)%N] for i in range(N)],x
rows = list(generate())
views = {"global":rows,"local":[r for r in rows if r[1]<8],
         "temporal":[r for r in rows if r[0]<12],
         "distributed":[r for r in rows if r[1] in (0,7,16,23)]}
for name, expected in views.items():
    with (ROOT / (name+".csv")).open(newline="") as f:
        reader=csv.reader(f)
        assert next(reader)==["t","id","received","signal","memory","effect"]
        actual=[tuple(map(int,r)) for r in reader]
    assert actual==expected, name
    print(name,len(actual),"records verified")
