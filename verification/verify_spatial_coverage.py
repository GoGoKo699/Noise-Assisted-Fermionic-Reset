"""Finite checks for the clean-path spatial coverage theorem.

Analytical arguments establish the uniform-in-size bounds. This program checks
the matrix identities, both parities, quantitative conservative constants,
projection-localization probabilities, and gap obstruction. No fitting of
asymptotic scaling and no access to phase records assumed.
"""
import json
from math import ceil, floor, exp, pi, sqrt
import numpy as np
from scipy.linalg import expm, eigvalsh, svdvals, solve_continuous_lyapunov
from scipy.sparse.linalg import expm_multiply
from scipy.sparse import eye, kron, csc_matrix, diags
import sys


def path(n):
    return np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)


def free_gramian(n, observation, T):
    k = np.arange(1, n + 1)
    theta = pi * k / (n + 1)
    E = 2 * np.cos(theta)
    V = sqrt(2 / (n + 1)) * np.sin(k[:, None] * theta[None, :])
    np.testing.assert_allclose(V.T @ V, np.eye(n), atol=1e-12)
    np.testing.assert_allclose(path(n) @ V, V * E, atol=1e-12)
    gap = E[:, None] - E[None, :]
    # Integrate e^{i(E_j-E_k)t}; sinc uses pi-normalized argument.
    kernel = T * np.sinc(gap*T/(2*pi)) * np.exp(1j*gap*T/2)
    return (V.T @ observation @ V) * kernel


def sublattice_case(n, b):
    h = path(n)
    P = np.diag([1.] + [0.] * (n-1))
    S = np.diag((np.arange(n) % 2 == 0).astype(float))
    gamma = b/n
    Q = P + gamma*S
    T = 2*(n+1)
    Gs = free_gramian(n, S, T)
    Ge = free_gramian(n, P, T)
    min_odd_fraction = eigvalsh(Gs)[0]/T
    max_end_gram = eigvalsh(Ge)[-1]
    assert min_odd_fraction >= 3/8-1e-11
    assert max_end_gram <= 300+1e-10

    A = -1j*h-Q/2
    K = expm(T*A)
    event_min = 1 - svdvals(K)[0]**2
    c = (3*b/4) / (1+sqrt(4*b)*(sqrt(4*b)+sqrt(300))/2)**2
    assert event_min >= c-1e-11

    # Independent integrated observable via the stable Lyapunov solution.
    # A† X + X A = -P; X_jj is probability of sink before first dephaser.
    X = solve_continuous_lyapunov(A.conj().T, -P)
    assert np.linalg.norm(A.conj().T@X + X@A + P) < 1e-8
    np.testing.assert_allclose(X, X.conj().T, atol=1e-10)
    p_sink = np.real(np.diag(X))
    D = 3*exp(3*(1+b)/2)
    amin = sqrt(3)*(pi/6-1/4)/(2*pi*D**2)
    assert min(p_sink) >= amin-1e-10
    assert max(p_sink) <= 1+1e-10
    return dict(n=n,b=b,odd_sites=ceil(n/2),odd_observability_fraction=float(min_odd_fraction),
                free_endpoint_gramian=float(max_end_gram), event_probability=float(event_min),
                event_certified_bound=c, min_localized_absorption=float(min(p_sink)),
                localized_certified_bound=amin)


def gap_case(L):
    # The interval excludes the sink and all dephasers.
    n = L+4
    h = path(n)
    P = np.diag([1.] + [0.] * (n-1))
    rates = np.zeros(n)
    rates[[0,1,L+2,L+3]]=[.13,2.,4.,.05]
    Q=P+np.diag(rates)
    psi=np.zeros(n)
    j=np.arange(1,L+1)
    psi[2:2+L]=np.sin(pi*j/(L+1))**2
    psi/=np.linalg.norm(psi)
    np.testing.assert_allclose(Q@psi,0,atol=1e-14)
    res=np.linalg.norm((h-2*np.eye(n))@psi)
    assert res <= 4*pi*pi/(L+1)**2 + 1e-12
    t=(L+1)**2/(32*pi*pi)
    A=-1j*h-Q/2
    y=expm(t*A)@psi
    assert np.linalg.norm(y-np.exp(-2j*t)*psi) <= t*res+1e-10
    no_event_overlap = abs(np.vdot(psi,y))**2
    assert no_event_overlap >= 49/64-1e-10
    # Reconstruct true one-body killed evolution in column-stacking vectorization.
    # T_t(X)=e^{t L}(X). This is independent of filling; evaluate occupancy
    # on the actual shifted covariance from the allowed Gaussian inputs.
    idn=eye(n,format='csc')
    Ac=csc_matrix(A)
    G=kron(idn,Ac,format='csc')+kron(Ac.conj(),idn,format='csc')
    diag_entries=np.zeros(n*n)
    diag_entries[np.arange(n)*(n+1)] = rates
    G+=diags(diag_entries, format='csc')
    initial=np.outer(psi,psi)
    out=expm_multiply(t*G,initial.ravel(order='F')).reshape((n,n),order='F')
    overlap=float(np.real(np.vdot(psi,out@psi)))
    assert overlap >= no_event_overlap-1e-10
    for p in (0,.1,.5,.9,1):
        coeff=(1-p) if p<=.5 else -p
        input_cov=p*np.eye(n)+coeff*initial
        assert eigvalsh(input_cov)[0]>=-1e-10 and eigvalsh(input_cov)[-1]<=1+1e-10
        output_cov=p*np.eye(n)+coeff*out
        bias=abs(np.real(np.vdot(psi,output_cov@psi))-p)
        assert bias>=49/128-1e-10
    return dict(L=L,n=n,time=t,scaled_bump_residual=res*(L+1)**2,
                no_event_overlap=float(no_event_overlap),true_overlap=overlap,
                min_filling_bias=overlap/2)


def main():
    result = {
        'sublattice': [sublattice_case(n,b) for b in (.25,1.,4.) for n in
                       (1,2,3,8,9,16,17,32,33,64,65,128,129)],
        'gap': [gap_case(L) for L in (1,2,3,8,16,32,64)],
    }
    print(f"checked {len(result['sublattice'])} odd-only cases and {len(result['gap'])} gap cases")
    print("worst odd observability fraction",min(x['odd_observability_fraction'] for x in result['sublattice']))
    print("largest free endpoint Gramian",max(x['free_endpoint_gramian'] for x in result['sublattice']))
    print("minimum first-event probability",min(x['event_probability'] for x in result['sublattice']))
    print("minimum localized absorption probability",min(x['min_localized_absorption'] for x in result['sublattice']))
    print("minimum filling-uniform gap witness",min(x['min_filling_bias'] for x in result['gap']))
    if len(sys.argv)>1:
        with open(sys.argv[1],'w') as f:
            json.dump(result,f,indent=2)
            f.write('\n')


if __name__=='__main__':
    main()
