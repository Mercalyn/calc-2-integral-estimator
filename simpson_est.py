import math

START = 1 # a
END = 5 # b
N = 8

# put f(x) after x:
fx = lambda x: (math.cos(x)) / x


# -------------------------------------
smpsMult = 0
acc = 0
deltaX = (END - START) / N
for i in range(N + 1):
    
    xi = (deltaX * i) + START # xi
    y = fx(xi) # f(xi)
    # print(f"{y}")
    
    # simpsons pattern is 1 .. 4 2 4 2 4 .. 1
    if (i == 0) or (i == N): # endcaps are 1
        smpsMult = 1
    elif (i % 2 == 1): # odd is 4
        smpsMult = 4
    else:
        smpsMult = 2 # even is 2
    
    # print(f"{smpsMult}")
    acc += (smpsMult * y)

# final is acc * deltaX / 3
acc *= deltaX
acc /= 3
print(f"{acc}")
        
    