#STRING METHODS 07.10.2025

# sent = input()
# sent = sent.split()
# for i in sent:
#     print (i)


# sent = input()
# sent = sent.split()
# for i in sent:
#     print(i[0], end= ".")

# sent = input()
# sent = sent.split("\\")
# for i in sent:
#     print(i)



# num = input()
# num = num.split()
# for i in num:
#     i = int(i)
#     print(i*"*")


#soltuion for python is awesome q8

# s = "Python is awesome"
# print(*s.split(),sep = "\n")



# a = ["Python", "is", "awesome"]
# print(*a,sep = "\n")



# print(*input().split(), sep ="\n")




# num = "192.168.1.1"

# num = num.split(".")
# flag = False
# for i in range(len(num)):
#     if int(num[i]) > 255 or int(num[num]) < 0:
#         flag = True
#         break
#     if len(num[i]) > 1 and num[i][0] == "0":
#         flag = True
#         break

# if flag ==True:
#     print("NO")
# else:
#     print("YES")






# x = " hello world"
# for i in range(9):
#     x = x.capitalize()
#     x = x.isalpha()
#     x = x.isnumeric()
#     x = x.isupper()
#     x = x.split()
#     x = x.title()
#     x = x.strip()
#     x = x.replace("e", "d")

# s = "Hello"
# x = s.find("e")
# y = s.lower()
# z = s.count("l")
# print(x,y,z)

# print("""
#       hrloo
#       to my 
#       game
#       """)

import random
x = random.randint(1,20)

answer = " "
while answer != "exit":
    try:
        answer = int(input(f"what is the square of : {x}\n"))
        if answer == x**2:
            print("Correct")
            break
        elif answer == "exit":
            break
        else:
            print("Incorrect, correct answer is",x*x)
    except:
        print("Wrong")
    
        
        
        # random question, methods use, exit whener u want