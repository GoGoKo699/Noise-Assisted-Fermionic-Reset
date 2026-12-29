"""Finite path observation and absorption checks."""
import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad

def run(n, m, seed):
    h = np.diag(np.ones(n-1),1)
    h += h.T.copy()
    e, v = np.linalg.eigh(h)
    rng = np.random.default_rng(seed)
    gamma = np.bincount(rng.integers(n, size=m), minlength=n)/m
    assert np.isclose(gamma.sum(), 1)
    gap = e[:, None]-e
    def gram(w, t):
        k = t*np.exp(0.5j*t*gap)*np.sinc(t*gap/(2*np.pi))
        return v @ (k*(v.T @ (w[:, None]*v))) @ v.T
    g = gram(gamma,n)
    assert np.allclose(gram(np.ones(n), n), n*np.eye(n))
    assert np.allclose(gram(gamma,n/2)
        + expm(0.5j*h*n) @ gram(gamma,n/2) @ expm(-0.5j*h*n),g)
    q = gamma.copy()
    q[0] += 1
    a = -1j*h - np.diag(q)/2
    y = expm(n*a)
    event = np.eye(n)-y.conj().T@y
    val, vec = np.linalg.eigh(event)
    assert val.min()>0 and val.max()<=1+1e-12
    coeff, basis = np.linalg.eig(a)
    u = np.linalg.solve(basis, vec[:,0])
    hazard = lambda t: q @ abs(basis @ (u*np.exp(coeff*t)))**2
    assert abs(quad(hazard,0,n,epsabs=1e-10,limit=300)[0]-val[0]) < 1e-8
    print("N, sites, free minimum, event minimum",n,(gamma>0).sum(), np.linalg.eigvalsh(g)[0],val[0])

for n, m in [(13,9),(32,14),(48,18)]:
    run(n,m,n+70)
ell, n = 8,63
psi = (2/(n+1))**.5 * np.sin(np.pi*np.arange(1,n+1)/ell)
assert np.linalg.norm(psi[ell-1::ell])<1e-12 and np.isclose(psi@psi,1)
assert np.isclose(n*psi[0]**2, 2*n*np.sin(np.pi/ell)**2/(n+1))
