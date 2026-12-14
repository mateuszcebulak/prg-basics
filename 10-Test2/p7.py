def f(array2D):
    quarters = [0,0,0,0]

    for i in array2D:
        x = i[0]
        y = i[1]

        if x > 0 and y > 0:
            quarters[0] +=1
        elif x < 0 and y > 0:
            quarters[1] +=1
        elif x < 0 and y < 0:
            quarters[2] +=1
        elif x > 0 and y < 0:
            quarters[3] +=1
    
    return quarters.index(max(quarters)) + 1\


print(f([[-3, 8], [7, 4], [8, 8]]))