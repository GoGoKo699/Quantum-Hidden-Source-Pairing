"""Check hidden-frame overlaps and exact three-copy measurement variance."""
import numpy as np


def swap(d):
    return np.eye(d*d).reshape(d,d,d,d).transpose(1,0,2,3).reshape(d*d,d*d)


rng = np.random.default_rng(491)
for d in (2, 3, 5):
    D = d*d
    for theta in (0.2, 1.0):
        r = (1-theta)*np.eye(D)/D + theta*(np.eye(D)+swap(d))/(d*(d+1))
        z = rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        u, _ = np.linalg.qr(z)
        v = np.kron(np.eye(d), u)
        s = v @ r @ v.conj().T
        a = theta**2/(d+1)**2
        assert np.isclose(D*np.trace(r@s), 1+a*(abs(np.trace(u))**2-1))
        if d != 2:
            continue
        w = 0
        for i,j in [(0,1),(1,2),(0,2)]:
            x = np.eye(D**3).reshape((D,)*6).swapaxes(i,j)
            w = w + x.reshape(D**3,D**3)/3
        state = np.kron(np.kron(s,s),s)
        p = np.trace(s@s)
        var = np.trace(state @ (w@w))-np.trace(state@w)**2
        assert np.isclose(np.trace(state@w),p)
        assert np.isclose(var,(1-p**2+2*(np.trace(s@s@s)-p**2))/3)
        assert not np.isclose(var,1-p**2)
print("Relative-frame overlaps and three-copy observable passed.")
