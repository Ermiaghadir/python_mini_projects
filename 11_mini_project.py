cs = []

i = input("choose: 1.add  2.remove  3.edit   \n")
if i == 1:
    name = input("name: ")
    cs.append(name)
    print(cs)
elif i == 2:
    name = input("name: ")
    cs.remove(name)
    print(cs)
elif i == 3:
    name = input("name: ")
    cs.remove(name)
    nname = input("new name: ")
    cs.append(nname)
    print(cs)
