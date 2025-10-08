# n1 = str(input())
# nd = n1[2]
# print(nd)

# minutes = int(input())
# hour = minutes // 60 
# left = minutes % 60
# print(hour, left)


# n = 256
# last_num = n % 10 
# first_num = n // 100
# middle_num = n % 100 // n
# print(last_num)

#n1 = int(input())
#print((n1 // 100)%10 + (n1 // 10 ) %10)
num1 = int(input())
num2 = int(input())

for i in range (num1, num2):
    if i % 17 == 0 or int((i // 10) % 10 == 9)== True or i % 3 == 0 and i % 5 == 0:
        print(i)
