"""Finite tests of critical reset. Python 3.10+, NumPy and SciPy. No input data."""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
import itertools
import math
import json
import argparse
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import expm_multiply, eigs, LinearOperator
from scipy.integrate import quad
from scipy.special import sici
from scipy.linalg import eigh, eig, expm

def check(ok, name):
    if not ok:
        raise RuntimeError(name)

def constants():
    k = np.pi / 2
    nu = 2*k*k
    def integrand(y):
        return k*k*((1-y)*np.sinc(y/4)**2-1)/y if y else -k*k
    c = nu*np.euler_gamma + 2*quad(integrand, 0, 1)[0]
    si, ci = sici(k)
    other = 2+3*k*k-2*k+2*k*k*(ci-np.log(k))-4*k*si
    check(abs(c-other) < 1e-11, "two integrals disagree")
    w = 8/np.pi**2
    m = w*np.exp(-c/nu)
    return dict(nu=nu, c=c, w=w, mean_at_center=m,
                variance_witness=m/(1+m), profile_at_center=-np.expm1(-m),
                quarter_shift=np.log(m/np.log(4/3)))

def hopping(n):
    r = np.abs(np.subtract.outer(np.arange(n), np.arange(n)))
    return (np.maximum(1, r)**(-1.5))*(r != 0)

def action(h):
    n = len(h)
    p = np.eye(n)[0]
    damp = 1-np.eye(n)+(p[:,None]+p[None,:])/2
    def op(x):
        X = x.reshape((n,n))
        return (1j*(h@X-X@h)+damp*X).ravel()
    return op

def network(h, contact):
    n = len(h)
    p = np.eye(n)[0]
    rates = 2*h*h/(1+contact*(p[:,None]+p[None,:])/2)
    K = np.diag(rates.sum(axis=1)+p)-rates
    vals, u = eigh(K, subset_by_index=(0,1))
    return dict(rate_n2=n*n*vals[0], weight=u[:,0].sum()**2/n,
                second_to_first=vals[1]/vals[0])

def spectral(n):
    h = hopping(n)
    op = action(h)
    A = LinearOperator((n*n,n*n), matvec=op, dtype=complex)
    eye = np.eye(n).ravel()
    # A is complex symmetric in matrix-unit coordinates. Use the bilinear
    # transpose pairing for its spectral projector, including off-diagonals.
    values, vectors = eigs(A, k=1, which='SR', v0=eye.astype(complex),
                           tol=1e-11, ncv=min(48,n*n), maxiter=50000)
    z, x = values[0], vectors[:,0]
    res = np.linalg.norm(op(x)-z*x)
    wt = (eye@x)**2/(x@x)/n
    check(res < 1e-9 and abs(z.imag)+abs(wt.imag)<1e-8 and z.real>0,
          "eigenpair or weight")
    if n<=12:
        K = np.column_stack([op(a) for a in np.eye(n*n)])
        w, vl, vr = eig(K, left=True, right=True)
        j = np.argmin(w.real)
        a, b = vl[:,j], vr[:,j]
        w2 = (eye@b)*np.vdot(a,eye)/np.vdot(a,b)/n
        check(abs(z-w[j])+abs(wt-w2)<1e-9, "dense left/right projector")
        t = 2*n*n/np.pi**2
        mx = (eye@expm(-t*K)@eye).real
    else:
        mx = None
    return dict(N=n, rate_n2=n*n*z.real, weight=wt.real,
                eigen_residual=res, mean_at_center_dense=mx,
                mean_at_center_first_mode=n*wt.real*np.exp(-2*n*n*z.real/np.pi**2),
                bare=network(h,False), contact=network(h,True))

def annihilators(n, fermion=True):
    a = []
    for j in range(n):
        x = np.zeros((2**n,2**n))
        for q in range(2**n):
            if q & (1<<j):
                s = (q & ((1<<j)-1)).bit_count() if fermion else 0
                x[q^(1<<j),q] = (-1)**s
        a.append(x)
    return a

def fock_generator(n, fermion=True):
    a = annihilators(n,fermion)
    h = hopping(n)
    H = sum(h[i,j]*(a[i].T@a[j]) for i in range(n) for j in range(n))
    eye = sp.eye(2**n)
    def kron(x,y):
        return sp.kron(x,y,format='csr')
    G = -1j*(kron(H,eye)-kron(eye,H.T))
    for L in [a[0]] + [x.T@x for x in a]:
        p = L.T@L
        G += kron(L,L)-(kron(p,eye)+kron(eye,p))/2
    return G, H

def rdm(a, rho, k):
    products = []
    for J in itertools.combinations(range(len(a)), k):
        x = np.eye(len(rho))
        for j in J:
            x = a[j]@x
        products.append(x)
    return np.array([[np.trace(x@rho@y.T) for y in products] for x in products])

def wedge(C,k):
    ids = list(itertools.combinations(range(len(C)),k))
    return np.array([[np.linalg.det(C[np.ix_(i,j)]) for j in ids] for i in ids])

def many_body(n):
    G, H = fock_generator(n)
    Gs, Hs = fock_generator(n,False)
    if n>=3:
        check(H[6,3]<0<Hs[6,3], "occupied spectator must reverse hopping sign")
    size = 2**n
    rho = np.zeros((size,size))
    rho[-1,-1] = 1
    K = np.array([j.bit_count() for j in range(size)])
    h = hopping(n)
    A = np.column_stack([action(h)(x) for x in np.eye(n*n)])
    a = annihilators(n)
    rows = []
    for t in (0.7, 2*n*n/np.pi**2, n*n/2):
        out = expm_multiply(t*G,rho.ravel()).reshape(rho.shape)
        C = rdm(a,out,1)
        predicted = (expm(-t*A)@np.eye(n).ravel()).reshape(h.shape)
        probs = np.diag(out).real
        M = K@probs
        var = K**2@probs-M**2
        cap = M-np.trace(C@C).real
        p = 1-probs[0]
        check(np.linalg.norm(C-predicted)<2e-10, "one-body closure")
        check(abs(probs.sum()-1)<2e-10 and var<=cap+2e-10 and
              p>=max(M/(1+M),1-np.exp(-M))-2e-10, "count bounds")
        for aa in (a,[x.T for x in a]):
            one = rdm(aa,out,1)
            for k in range(2,n+1):
                check(np.linalg.eigvalsh(wedge(one,k)-rdm(aa,out,k))[0]>-1e-10,
                      "exterior power comparison")
        vac = np.zeros_like(rho)
        vac[0,0] = 1
        effect = expm_multiply(t*G.conj().T,vac.ravel()).reshape(rho.shape)
        check(abs(np.linalg.eigvalsh(effect)[0]-probs[0])<2e-10,"vacuum effect")
        spin = expm_multiply(t*Gs,rho.ravel()).reshape(rho.shape)
        rows.append(dict(N=n,t=t,M=M,variance=var,cap=cap,p_nonempty=p,
                         wick_vacuum_excess=np.linalg.det(np.eye(n)-C).real-probs[0],
                         spin_mean=(K@spin.diagonal()).real))
    return rows

if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--sizes", nargs="+", type=int, default=[8,16,32,64,128])
    args=parser.parse_args()
    check(min(args.sizes)>=4,"use N >= 4 for eigs")
    rows=[row for n in [2,3,4,5] for row in many_body(n)]
    check(max(r["wick_vacuum_excess"] for r in rows)>1e-5,"Gaussian negative control")
    check(max(abs(r["spin_mean"]-r["M"]) for r in rows)>1e-5,"spin negative control")
    print(json.dumps(dict(constants=constants(),fock=rows,
                          spectral=[spectral(n) for n in args.sizes]),indent=2))
