#!/usr/bin/env python3
"""Independent second implementation: Cartesian coordinates with exact
rational arithmetic. (q,r) -> (q + r/2, (r/2)*sqrt(3)); squared distance
is (dq+dr/2)^2 + 3*(dr/2)^2 as an exact Fraction. No code shared with
verify.py beyond reading sets.json."""
import json
from fractions import Fraction
def sqdist(a,b):
    dq=Fraction(a[0]-b[0]); dr=Fraction(a[1]-b[1])
    return (dq+dr/2)**2 + 3*(dr/2)**2
data=json.load(open("sets.json"))
for s in data["sets"]:
    pts=[tuple(p) for p in s["points_axial"]]
    assert len(set(pts))==len(pts)
    for a in pts:
        ds={sqdist(a,b) for b in pts if b!=a}
        assert len(ds)<=s["k"], (a,len(ds),s["k"])
        assert all(d>0 for d in ds)
    print(f"n={len(pts)} k={s['k']} PASS (exact Fraction Cartesian)")
# adversarial: mutate one coordinate of the largest set, expect failure at same k
pts=[tuple(p) for p in data["sets"][-1]["points_axial"]]
mut=pts[:-1]+[(pts[-1][0]+7,pts[-1][1]-3)]
bad=max(len({sqdist(a,b) for b in mut if b!=a}) for a in mut)
assert bad>data["sets"][-1]["k"], bad
print(f"mutation control rejected (max pin {bad} > {data['sets'][-1]['k']})")
print("SECOND IMPLEMENTATION PASSED")
