def f(n):
    chuj = "*"
    if n == 0:
        return ""
    elif n ==1:
        return"*" 
    for i in range(0,n-1):
        chuj+="/*"

    return chuj
        
print(f(2))
        
