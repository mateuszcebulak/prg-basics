###
# Prints some array elements
#
arr = [2, 3, 7, 5, 4]
leng = len(arr)
num = leng //2
print(arr)
print('Number of elements', len(arr))
print('First value', arr[0])
print('Second value', arr[1])
print('last value', arr[-1])
print('last but one', arr[leng-2:leng-1])
print('Sum of the first and Second value', arr[0] + arr[-1])
print('Middle value', arr[num])
arrayss = ""
for i in  range(0,leng):
    arrayss += " " + str(arr[i])

print(arrayss)