num = int(input("Enter a number: "))

order = len(str(num))
temp = num
result = 0

while temp > 0:
    digit = temp % 10
    result += digit ** order
    temp //= 10

if result == num:
    print("Armstrong number")
else:
    print("Not an Armstrong number")
