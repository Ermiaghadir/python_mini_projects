num = 0
sum = 0
while True:
    x = int(input("number: "))
    if x == 0:
        break
    sum += x
    num += 1
    print(sum / num)
