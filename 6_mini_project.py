num1  = int(input("number1: "))
num2  = int(input("number2: "))


if num1>num2:
    min = num2
    max = num1
else:
    min = num1
    max = num2

    while min < max:
        min += 1
        if min == max:
            break
        print(min)