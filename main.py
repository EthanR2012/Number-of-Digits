num = int(input("Enter a number: "))
digits = 0
if num == 0:
    print("Total digits: 1")
while num > 0:
    num = num // 10
    digits += 1

print("Total digits: ", digits)