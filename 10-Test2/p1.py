def f(rpn_expression):
    stack = []

    for x in rpn_expression.split():
        if x == "+":
            b = stack.pop()
            a = stack.pop()
            stack.append(a + b)
        elif x == "-":
            b = stack.pop()
            a = stack.pop()
            stack.append(a - b)
        else:
            stack.append(int(x))

    return stack[0]

print(f("2 3 - 2 5 + -"))