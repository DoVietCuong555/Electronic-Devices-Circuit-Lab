"""Dem so dao dat (ground island) trong file .asc: cac FLAG 0 khong noi voi nhau bang day.
Chay: python tools/check_ground.py ltspice/Lab3/*.asc   -> moi file phai ra islands=1 (OK)."""
import sys,re
def islands(fn):
    W=[];G=[]
    for l in open(fn,encoding='latin-1'):
        p=l.split()
        if p[:1]==['WIRE']: W.append(tuple(map(int,p[1:5])))
        elif p[:1]==['FLAG'] and p[3]=='0': G.append((int(p[1]),int(p[2])))
    par={}
    def f(a):
        par.setdefault(a,a)
        while par[a]!=a: par[a]=par[par[a]];a=par[a]
        return a
    def u(a,b): par[f(a)]=f(b)
    pts=set(G)
    for x1,y1,x2,y2 in W: pts|={(x1,y1),(x2,y2)}
    for x1,y1,x2,y2 in W:
        u((x1,y1),(x2,y2))
        for q in pts:  # T-junction on segment
            if x1==x2==q[0] and min(y1,y2)<=q[1]<=max(y1,y2): u(q,(x1,y1))
            if y1==y2==q[1] and min(x1,x2)<=q[0]<=max(x1,x2): u(q,(x1,y1))
    return len(G),len({f(g) for g in G})
for fn in sys.argv[1:]:
    n,i=islands(fn); print(f"{fn}\tflags={n}\tislands={i}\t{'OK' if i==1 else 'FIX'}")
