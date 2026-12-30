"""Direct lab-frame products, no rotating-frame expansion in the propagator."""
from math import sin, cos, sqrt, pi
from cmath import exp


def column(w, segments):
    a,b = 1+0j,0j
    time = 0
    for dt,g in segments:
        length = sqrt(w*w+abs(g)**2)
        c = cos(dt*length/2)
        q = -1j*sin(dt*length/2)/length
        a,b = c*a+q*(w*a+g.conjugate()*b), c*b+q*(g*a-w*b)
        time += dt
    return exp(1j*w*time/2)*a,exp(-1j*w*time/2)*b


segments = [(1.,.6+.9j),(.5,-.8j),(.75,-.4+.3j)]
energy = sum(dt*abs(g)**2 for dt,g in segments)
for w in [100,200,400,800,1600]:
    a,b = column(w,segments)
    assert abs(a-1+1j*energy/(4*w))*w**2 < 6
    assert abs(a-1-1j*energy/(4*w))*w**2 > 6

T = 16*pi
g = pi/T
a,b = column(0,[(T,g)])
assert abs(a)<1e-12 and abs(b+1j)<1e-12
total = harmonic = population = corrected = 0.
for j in range(1,4097):
    a,b = column(j,[(T,g)])
    beta = T*g*g/(2*(sqrt(j*j+g*g)+j))
    assert abs(a.real-cos(beta))<2e-10
    total += beta
    harmonic += pi*pi/(4*T*j)
    population += abs(b)**2
    corrected += sqrt(abs(a-exp(-1j*beta))**2+abs(b)**2)
    if j in (32,256,4096):
        print(j, "angle sum",total,"leakage sum",population,"corrected bound",corrected)
assert 0.999 < total/harmonic <= 1
assert population < 1e-4 and sin(total) > .3 and corrected < .01
