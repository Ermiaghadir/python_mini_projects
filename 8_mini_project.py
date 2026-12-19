em = input("email:")
x = em . find("@")
print("username: ",em[:x])
print("gmail.com: ",em[x+1:])