def f(c):
    order = "AKQJT98765432"
    result = ""
    
    for i in order:
        if i in c:
            result += i

    return result

print(f("73KA2"))