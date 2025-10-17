a = 0
b = 2
n = 4
stepSize = (b - a) / n
fn = lambda x: 4 * (x**2)


rAcc = 0
lAcc = 0

for i in range(1, n + 1):
    rEnd = a + (i * stepSize)
    lEnd = a + ((i - 1) * stepSize)
    # print(f"{i} -- r:{rEnd} -- l:{lEnd}")
    
    ryVal = fn(rEnd)
    lyVal = fn(lEnd)
    # print(f"{yVal}")
    
    rAcc += (ryVal * stepSize)
    lAcc += (lyVal * stepSize)
    
print(f"${rAcc}")
print(f"${lAcc}")