import math

DOMAIN_X = [2, 10] # [a, b]
# put f(x) after x:
fx = lambda x: math.pow(x, 2) - 64


# ---------------------------------
n = 4
prevVal = 0
relErr = 0

for _ in range(8):
    deltaX = (DOMAIN_X[1] - DOMAIN_X[0]) / n
    deltaHalfX = deltaX / 2
    acc = 0
    for i in range(n):
        # print(f"{i}")
        
        x = DOMAIN_X[0] + (deltaX * i) + deltaHalfX
        # print(f"{x}")
        
        acc += fx(x)

    # finally mult by deltaX
    acc *= deltaX
    print(f"{acc}")
    
    # check relative err from new
    relErr = (acc - prevVal) / acc
    prevVal = acc
    
    # print(f"{relErr}")
    
    # double the n
    n *= 2
    
    