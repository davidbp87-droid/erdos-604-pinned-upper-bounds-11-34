#!/usr/bin/env python3
"""Verify explicit locally-k-distance sets in triangular-lattice axial coords.
Point (q,r) = q*(1,0) + r*(1/2, sqrt(3)/2); squared distance between
(q,r),(q',r') is dq^2+dq*dr+dr^2 (exact integer)."""
import json, sys
def d2(a,b):
    dq=a[0]-b[0]; dr=a[1]-b[1]
    return dq*dq+dq*dr+dr*dr
def check(pts,k):
    if len({tuple(p) for p in pts})!=len(pts): return False,"duplicate point"
    counts=[]
    for a in pts:
        counts.append(len({d2(a,b) for b in pts if b!=a}))
    if max(counts)>k: return False,f"max pin {max(counts)} > {k}"
    return True,counts
def main():
    data=json.load(open("sets.json"))
    table={}
    for s in data["sets"]:
        pts=s["points_axial"]; k=s["k"]
        ok,info=check(pts,k)
        assert ok,info
        total=len({d2(a,b) for i,a in enumerate(pts) for b in pts[i+1:]})
        print(f"n={len(pts)} k={k} pin-counts={sorted(info)} total-distances={total} PASS")
        # subsets: any m<=n subset is locally k, so f(m)<=k
        for m in range(2,len(pts)+1):
            if m not in table or k<table[m]: table[m]=k
    print("f(n) upper bounds (nonzero-distance convention):")
    print({n:table[n] for n in range(11,35)})
    expected={11:5,12:5,13:6,14:7,15:7,16:7,17:8,18:8,19:8,20:9,21:9,
              22:10,23:10,24:10,25:11,26:11,27:11,28:12,29:13,30:13,
              31:13,32:14,33:14,34:14}
    assert {n:table[n] for n in range(11,35)}==expected
    # negative controls: each must be rejected
    pts=data["sets"][0]["points_axial"]; k=data["sets"][0]["k"]
    controls=[
        (pts[:-1]+[[10,10]],k),          # far-away point raises pin counts
        (pts+[pts[0]],k),                # duplicate
        (pts,k-1),                       # claimed k too small
        ([[0,0],[1,0],[2,0],[3,0],[4,0],[5,0]],2),  # collinear, pin sees 5
    ]
    for cpts,ck in controls:
        ok,_=check(cpts,ck)
        assert not ok, "negative control not rejected"
    print(f"negative controls: {len(controls)}/{len(controls)} rejected")
    print("ALL CHECKS PASSED")
if __name__=="__main__":
    main()
