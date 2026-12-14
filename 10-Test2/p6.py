def f(address):
    letters = ""
    numbers = ""

    for i in address:
        if i.isalpha() and numbers == "":
            letters += i
        elif i.isdigit():
            numbers += i
        else:
            return False

    if not address.isascii():
        return False

    if 1<= len(letters) <= 2 and 1 <= len(numbers) <= 4:
        return numbers[0] != "0"
    return False

print(f("PC11123"))