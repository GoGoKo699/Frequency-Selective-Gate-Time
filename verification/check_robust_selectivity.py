"""Quadrature plus direct integration of the gain derivative. Uses NumPy and SciPy."""
from math import pi
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import ellipk, ellipe, ellipj


def parameters(m):
    K = ellipk(m)
    d = 1-ellipe(m)/K
    w = (1-2*d)**(-.5)
    c = 2*w*w*(m-d)
    h = 2*w*w*np.sqrt(m*(1-2*d)+d*d)
    return K, w, c, h, 2*K/w


def longitude(m):
    K, w, c, h, P = parameters(m)

    def rate(t):
        f = 2*w*np.sqrt(m)*np.cos(t)
        return h*(c-f*f/2)/(h*h-f*f)/(w*np.sqrt(1-m*np.sin(t)**2))

    return 2*quad(rate, 0, pi/2, epsabs=1e-12, epsrel=1e-12)[0]


def check():
    m = brentq(lambda z: longitude(z)+pi/3, .2, .6, xtol=1e-14)
    K, w, c, h, P = parameters(m)
    length = 3*P
    print("parameter, area, area squared / 4", m, length, length**2/4)
    assert abs(length-8.0934956856) < 1e-9
    for z in (.05, .2, m, .51, .72):
        step = 1e-6
        _, _, c0, h0, _ = parameters(z)
        secant = (parameters(z+step)[-1]-parameters(z-step)[-1])
        secant /= longitude(z+step)-longitude(z-step)
        np.testing.assert_allclose(secant, c0/h0-h0/2, rtol=1e-6)

    def simulate(taper, detuning):
        def rhs(s, y):
            speed = 1-taper*np.cos(2*pi*s)
            arc = length*(s-taper*np.sin(2*pi*s)/(2*pi))
            sn = ellipj(w*arc-K, m)[0]
            u = length*speed*np.exp(2j*np.arcsin(np.sqrt(m)*sn))
            pulse = -.5j*np.array([[0, u.conjugate()], [u, 0]])
            gen = pulse-.5j*np.diag([detuning, -detuning])
            U, V = y.reshape(2, 2, 2)
            return np.array([gen@U, gen@V+pulse@U]).ravel()
        start = np.array([np.eye(2), np.zeros((2, 2))], complex).ravel()
        sol = solve_ivp(rhs, (0, 1), start, method='DOP853', rtol=1e-12, atol=1e-13)
        assert sol.success
        U, V = sol.y[:, -1].reshape(2, 2, 2)
        free_adj = np.diag(np.exp(.5j*np.array([detuning, -detuning])))
        return free_adj@U, V

    for taper in (0, 1):
        U, V = simulate(taper, 0)
        np.testing.assert_allclose(U, -1j*np.array([[0, 1], [1, 0]]), atol=1e-9)
        assert np.linalg.norm(V) < 1e-9
        print("taper", taper, "gain derivative norm", np.linalg.norm(V))

    # The illustrative cosine taper has energy 3/2 times the area squared.
    Q = 1.5*length**2
    for detuning in (100, 200, 400, 800):
        M, _ = simulate(1, detuning)
        target = np.diag(np.exp(-1j*Q/(4*detuning)*np.array([1, -1])))
        error = np.linalg.norm(M-target, 2)
        print("detuning and scaled residual", detuning, detuning**2*error)
        assert detuning**2*error < 150


if __name__ == "__main__":
    check()
