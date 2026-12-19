"""AXIOM / CON-001: independent reproduction of the CERT-001 enclosure.

Run with Python 3 (standard library only):
    python CON-001_CERT-001_independent.py

All bounds and comparisons use outward-rounded intervals of integers
scaled by 10**40. Floating-point numbers are NOT used in certification,
only in the printed approximations. The candidate was discovered separately
and is treated as exact decimal rationals.

Cofactor weights annihilate the three basis functions by the determinant
identity. The residual is even, so verify on [-1,0] using a complete
binary subdivision and the mean-value form.
This is independent verification code, not an audit of the original Arb code.
"""
from fractions import Fraction as F
from itertools import permutations
from math import factorial
if not __debug__:
    raise RuntimeError("Run without -O: assertions are certification checks.")
from collections import deque
S=10**40
def ceildiv(a,b): return -((-a)//b)
class I:
    def __init__(self,a,b=None):
        a=F(a); b=a if b is None else F(b)
        self.a=a.numerator*S//a.denominator
        self.b=ceildiv(b.numerator*S,b.denominator)
    @classmethod
    def raw(cls,a,b):
        z=object.__new__(cls); z.a=a;z.b=b;return z
    def __add__(x,y):
        if not isinstance(y,I):y=I(y)
        return I.raw(x.a+y.a,x.b+y.b)
    __radd__=__add__
    def __neg__(x):return I.raw(-x.b,-x.a)
    def __sub__(x,y):return x+(-y if isinstance(y,I) else -I(y))
    def __rsub__(x,y):return -x+y
    def __mul__(x,y):
        if not isinstance(y,I):y=I(y)
        p=[a*b for a in (x.a,x.b) for b in (y.a,y.b)]
        return I.raw(min(p)//S,ceildiv(max(p),S))
    __rmul__=__mul__
    def __truediv__(x,y):
        if not isinstance(y,I):y=I(y)
        assert y.a*y.b>0
        p=[F(a*S,b) for a in (x.a,x.b) for b in (y.a,y.b)]
        l=min(p);r=max(p)
        return I.raw(l.numerator//l.denominator,ceildiv(r.numerator,r.denominator))
    def abs(x):
        return I.raw(0,max(-x.a,x.b)) if x.a<=0<=x.b else I.raw(min(abs(x.a),abs(x.b)),max(abs(x.a),abs(x.b)))
    def disp(x):return (float(F(x.a,S)),float(F(x.b,S)))
def exp01(x):
    assert x.a>=0 and x.b<=S
    t=s=I(1)
    for j in range(1,33):
        t=t*x/j;s=s+t
    # sum_{j>=33} x^j/j! <= 2/33!, for x in [0,1].
    return s+I(0,F(2,factorial(33)))
def funcs(x):
    s=I(1)/(1+exp01(-x));u=s*(1-s)
    second=u*(1-2*s);third=u*(1-6*u)
    fourth=second*(1-12*u)
    return u,second,third,fourth
def det3(A):
    res=I(0)
    for p in permutations(range(3)):
        sign=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
        res+=sign*A[0][p[0]]*A[1][p[1]]*A[2][p[2]]
    return res
def lower():
    xs=[F(-1),-F(10649,12500),-F(9537,20000),F(0)]
    B=[];qs=[]
    for x in xs:
        u,v,t,_=funcs(I(x));B.append([I(1),u,I(x)*v]);qs.append(t/6)
    ys=[(-1)**i*det3([B[j] for j in range(4) if j!=i]) for i in range(4)]
    den=sum(y.abs() for y in ys);num=sum(y*q for y,q in zip(ys,qs)).abs()
    result=num/den/2
    assert den.a>0 and result.a>=I('0.000002165124650').b
    print('Exact lower comparison passed:', result.disp(),flush=True)
def upper(alpha,delta,beta):
    A,D,B=map(I,(alpha,delta,beta))
    threshold=I('0.000004330250340')
    def r(x):
        u,v,t,_=funcs(x)
        return t/6+A*x*v+D*u+B
    def rp(x):
        u,v,t,z=funcs(x)
        return z/6+A*(v+x*t)+D*v
    # Even residual: cover [-1,0] by binary subdivision with no gaps.
    boxes=deque([(F(-1),F(0),0)])
    count=leaves=depth=worst=0
    while boxes:
        a,b,d=boxes.popleft()
        count+=1;depth=max(depth,d)
        if count>100000:raise RuntimeError('box limit')
        m=(a+b)/2
        val=r(I(m)).abs()+I((b-a)/2)*rp(I(a,b)).abs()
        if val.b<=threshold.a:
            leaves+=1;worst=max(worst,val.b)
        else:
            boxes.append((a,m,d+1));boxes.append((m,b,d+1))
    assert 2*leaves-1==count
    assert worst<=threshold.a
    print('Exact upper comparison passed:',dict(boxes=count,leaves=leaves,depth=depth,upper_display=float(F(worst,2*S))),flush=True)
if __name__=='__main__':
    lower()
    # Exact decimal rational candidate; no discovery solver is invoked.
    upper(
        "0.1748648112414789130703213726295062",
        "-0.01780822705120612813848616690201025",
        "0.02528105984681887035122450534171933",
    )
    print("CERTIFIED TARGET ENCLOSURE: 2.165124650e-6 <= C* <= 2.165125170e-6")
