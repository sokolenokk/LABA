print("Enter 1st number")
a = int(input())

print("Enter 2nd number")
b = int(input())

print("Select in action")
count = int(input())

if (count == 1):
    print(a+b)
elif (count == 2):
    print(a*b)
elif (count == 3):
    print(a-b)
else:
    print(a/b)
