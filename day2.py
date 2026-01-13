# favcountry = input("which is ur fav country: ")
# print("my fav country is",favcountry)


a = int(input("enter ur first num  : "))
b = int(input("enter ur second num : "))
op = str(input("what is ur operation?: " ))

if (op=="+" or "add"):
    print(a+b)
elif (op=="-" or "subtract"):
    print(a-b)
elif (op=="*" or "multiply"):
    print(a*b)
elif (op=="%" or "percentage"):
    print(a%b)    
else:
    print("error hai ")    