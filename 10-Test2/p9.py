def f(arr):
    for i in arr:
        if arr.count(i) % 2 ==1:
            return i

print(f([4,4,27,27,27]))