import math as m

def dotProduct(a1,a2):
    if(len(a1) != len(a2)):
        return False
    n = len(a1)
    dp = 0
    for i in range(n):
        dp+=a1[i] * a2[i]
    return dp

def cosineSimilarity(dp,l1,l2):
    l = l1*l2
    return dp/l

def length(a):
    s = 0
    for i in range(len(a)):
        s+=(a[i] * a[i])

    return m.sqrt(s)



a = [1, 2, 2]
b = [1, 2, 2]

dp = dotProduct(a, b)

l1 = length(a)
l2 = length(b)

print(cosineSimilarity(dp, l1, l2))
