def f(comp,phone):
    friends = 0
    for i in comp:
        if i in phone:
            friends +=1
        else:
            friends +=1
    for i in phone:
            if i in comp:
                friends +=0
            else:
                friends +=1
    return friends