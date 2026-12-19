def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    ans = 0.0
    for i in range(len(a)):
        aa = a[i]
        bb = b[i]
        ans += (aa-bb)**2


    return ans**(1/2)

