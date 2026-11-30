"""Modelo de financiación del bloque gratuito de agua con una tarifa por bloques.

Reproduce los cálculos de necesidades/agua/financiacion-tarifa-por-bloques.md.

Supuestos (ver el documento):
- Población N = 48 M; consumo medio 128 L/persona/día y precio medio 2,02 EUR/m3 (INE 2024).
- El consumo por persona sigue una lognormal con media 128 L y coeficiente de variación `cv` (SUPUESTO: el INE solo publica la media).
- Un bloque gratuito de B L/persona/día; por encima, un precio marginal p2.
- Recaudación neutra: lo que se paga por encima del bloque iguala la factura doméstica actual (R0).
- Elasticidad-precio constante `eps` aplicada al precio marginal (SUPUESTO; extrapolar a subidas grandes es dudoso).
Uso: python modelo_bloques.py
"""
import math, statistics
from statistics import NormalDist

N=48e6; MEAN=128.0; P0=2.02
R0=N*MEAN*365/1000*P0   # EUR/año, factura doméstica a precio medio

def grid(cv, n=20000):
    # lognormal con media MEAN y coef. de variación cv
    s2=math.log(1+cv**2); mu=math.log(MEAN)-s2/2; s=math.sqrt(s2)
    nd=NormalDist()
    return [math.exp(mu+s*nd.inv_cdf((i+0.5)/n)) for i in range(n)]

def bill_vol(cs,B,p2,eps):
    # volumen por encima del bloque y recaudación (por persona media)
    v=0.0
    for c in cs:
        if c<=B: continue
        c2=max(c*(p2/P0)**eps,B)
        v+=c2-B
    return v/len(cs)   # L/día por persona por encima del bloque

def solve(cs,B,eps):
    lo,hi=P0,60.0
    for _ in range(80):
        mid=(lo+hi)/2
        rev=N*bill_vol(cs,B,mid,eps)*365/1000*mid
        if rev<R0: lo=mid
        else: hi=mid
    return (lo+hi)/2

def total_vol(cs,B,p2,eps):
    t=0
    for c in cs:
        t+= c if c<=B else max(c*(p2/P0)**eps,B)
    return t/len(cs)

if __name__=='__main__':
    print('R0 (M EUR):',round(R0/1e6))
    for cv in (0.3,0.5,0.8):
        cs=grid(cv,4000)
        print(f'\n== CV={cv}')
        for B in (20,50,100):
            share_above=sum(1 for c in cs if c>B)/len(cs)
            for eps in (0.0,-0.1,-0.3,-0.5):
                p2=solve(cs,B,eps)
                tv=total_vol(cs,B,p2,eps)
                print(f'B={B:3d} eps={eps:5.1f} p2={p2:5.2f} EUR/m3 ({(p2/P0-1)*100:4.0f}%) consumo medio {tv:5.1f} L ({(tv/MEAN-1)*100:5.1f}%) personas>B {share_above*100:4.0f}%')
