
num= int(input("Ente the num"))
c= num
add = 0
mul = 1

while num != 0:
    rem = num % 10
    add = add + rem
    mul = mul * rem
    num = num // 10

print(add,mul)
if add + mul == c:
    print("NUMBER IS A SPECIAL  NUMBER")

else:
    print("NUMBER IS A SPECIAL NUMBER")

