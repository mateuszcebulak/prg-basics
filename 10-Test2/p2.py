def f(a,b):
    sum = 0
    x = 0
    y = 1
    while x <= b:
        if x >= a:
            sum+= x
        x,y = y,x+y

    return sum

print(f(6,21))