import math

def selu(x: list) -> list:
    
    lam = 1.0507
    alp = 1.6733
    return list(map(lambda z: lam*z if z > 0 else lam*alp*(math.exp(z)-1), x))