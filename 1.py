a = int(input())
b = int(input())
c = int(input())

if a == b == c:
    print("equilateral")
elif a == b or a == c or b == c:
    print("equilateral")
else:
    print("not equilateral")