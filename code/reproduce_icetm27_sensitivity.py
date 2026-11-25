import numpy as np, math
from scipy.integrate import quad_vec
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler

PI=math.pi
THETA_REF=np.array([0.75,1.60,1.00,0.08],float)
LOWER=np.array([0.65,1.40,0.70,0.04],float)
UPPER=np.array([0.85,1.80,1.30,0.12],float)
D_S=np.diag((UPPER-LOWER)/2.0)

STRONG=[(1,0.0258358429),(1,0.0291080777),(1,0.0718558547),(1,0.0731057976),
        (6,0.0039108548),(6,0.0077909896),(6,0.0220675318),(6,0.0425662726),
        (12,0.0023021398),(12,0.0061400233),(12,0.0461525046),(12,0.0494576715)]
WEAK=[(1,0.0128601864),(1,0.0660705366),(1,0.0797215511),(1,0.0949020687),
      (6,0.0027487352),(6,0.0043842380),(6,0.0189135163),(6,0.0507982012),
      (12,0.0878113126),(12,0.0909931816),(12,0.0929269571),(12,0.0958397363)]
RANK_DEF=[(1,float(t)) for t in np.linspace(0.0025,0.08,12)]

def Ealpha_neg(alpha, x):
    x=np.asarray(x,float); out=np.empty_like(x)
    small=x<1.5
    for i in np.where(small)[0]:
        xi=float(x[i]); s=0.0
        for n in range(600):
            term=((-xi)**n)/math.gamma(alpha*n+1.0)
            s2=s+term
            if abs(term)<5e-16*max(1.0,abs(s2)):
                s=s2; break
            s=s2
        out[i]=s
    if np.any(~small):
        xx=x[~small]
        sa=math.sin(PI*alpha); ca=math.cos(PI*alpha)
        tau=xx**(1.0/alpha)
        def f(y):
            ey=np.exp(y); ra=np.exp(alpha*y)
            den=ra*ra+2*ca*ra+1.0
            return np.exp(-tau*ey)*ra*sa/(PI*den)
        hi=max(8.0,float(np.log(60.0/np.min(tau))))
        out[~small]=quad_vec(f,-50,hi,epsabs=2e-13,epsrel=2e-13,limit=200)[0]
    return out

def forward(theta,obs):
    a,b,k,r=map(float,theta)
    ks=np.array([q[0] for q in obs],int)
    ts=np.array([q[1] for q in obs],float)
    lam=(ks*PI)**2
    rate=k*lam**(b/2.0)+r
    return Ealpha_neg(a,rate*ts**a)

def sens_fd(theta,obs,rel_step=1e-5):
    S=np.empty((len(obs),4))
    for j in range(4):
        h=rel_step*D_S[j,j]
        tp=np.array(theta,float); tm=np.array(theta,float)
        tp[j]+=h; tm[j]-=h
        S[:,j]=(forward(tp,obs)-forward(tm,obs))/(2*h)
    return S

def latin_hypercube(n,d,rng):
    X=np.empty((n,d))
    for j in range(d):
        perm=rng.permutation(n)
        X[:,j]=(perm+rng.random(n))/n
    return LOWER+X*(UPPER-LOWER)

# Design and sensitivity verification
for name,obs in [('strong',STRONG),('weak',WEAK),('rank_deficient',RANK_DEF)]:
    sv=np.linalg.svd(sens_fd(THETA_REF,obs)@D_S,compute_uv=False)
    rank=int(np.sum(sv/sv[0]>1e-8))
    print(name, 'singular_values=',sv,'rank=',rank)
