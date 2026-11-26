from itertools import product

Q=(1,-10,43,-112,212,-314,371,-366,292,-172,78,-2,-25,16,-12)
P=(0,12,-77,201,-306,330,-240,147,-133,93,-269,375,-285,284,-92,-12,16,-48)

def counts(u,v,limit):
    vec=[1]*9
    out=[9]
    weights=(1,u,v)
    for _ in range(limit):
        nxt=[0]*9
        for a,b,c in product(range(3),repeat=3):
            i,j,k=sorted((a,b,c))
            nxt[3*b+c]+=vec[3*a+b]*weights[k-j]
        out.append(sum(nxt))
        vec=nxt
    return out

def trim(f):
    while f and not f[-1]:
        f.pop()
    return f

def gcd_mod(f,g,p):
    f,g=trim([v%p for v in f]),trim([v%p for v in g])
    while g:
        while len(f)>=len(g):
            h=f[-1]*pow(g[-1],-1,p)%p
            off=len(f)-len(g)
            for j,v in enumerate(g):
                f[off+j]=(f[off+j]-h*v)%p
            trim(f)
        f,g=g,f
    return tuple(v*pow(f[-1],-1,p)%p for v in f)

weighted=[counts(u,v,53) for u,v in [(1,1),(-1,1),(0,1),(0,-1)]]
a=[0]
for n in range(1,54):
    w=[s[n] for s in weighted]
    val=w[0]+w[1]-w[2]+w[3]
    assert val%2==0
    a.append(val//2)
for n in range(54):
    assert sum(Q[j]*a[n-j] for j in range(min(14,n)+1))==(P[n] if n<len(P) else 0)
for p in (5,7,11,13,17):
    if Q[-1]%p and P[-1]%p and gcd_mod(P,Q,p)==(1,):
        break
else:
    raise AssertionError("No coprimality certificate.")
print("Q*a=P through degree 53; 36 consecutive residuals vanish; gcd mod",p,"is 1.")
