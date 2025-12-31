num = int(input("Enter a no.: "))

digs = len(str(num))

result = 0

temp = num
while temp > 0:
    dig = temp % 10
    result += dig ** digs 
    temp //= 10

if num == result:
    print("It is an Armstrong number")
else:
    print("It is not an Armstrong number")
    