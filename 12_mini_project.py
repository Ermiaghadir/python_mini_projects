d = {}
while True:
    n = input("name: ")
    if n == "0":
        break
    a = input("age: ")
    c = input("city: ")
    
    d["name"] = n
    d["age"] = a
    d["city"] = c

print(d)