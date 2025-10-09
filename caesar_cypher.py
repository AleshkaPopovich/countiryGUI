#a = 97 z = 122, A = 65  Z = 90  num1 = ord("A")

#encyption algorithm


def encryption():
    global message
    global rotation
    new_mes = list(message)
    for i in message:
        print(chr(ord(i)+rotation),end="")

def decryption():
    global message
    global rotation
    new_mes = list(message)
    for i in message:
        print(chr(ord(i)-rotation),end="")
    
        
message = input()
q1 = input("Do you want to encrypt(enc) or decrypt(dec) this message?\n")
if q1 == "enc":
    rotation = int(input("What rotation do you want\n"))
    encryption()
if q1 == "dec":
    rotation = int(input("What rotation do you want it to go back by\n"))
    decryption()

    
# num = int(input())
# s = "abcjojejf"
# print(s[num%len(s)])