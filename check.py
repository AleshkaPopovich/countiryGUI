# sent = "input"

# for i in range(len(sent)):
#     for j in sent:
#         if j in sent == " ":
#             print()
#         else:
#             print(j)
            
            
# s = input()
# n = len(s)

# for i in range(n):                              # outer loop over indices
#     # start a word only at the first char or right after whitespace
#     if s[i].isspace():
#         continue
#     if i == 0 or s[i-1].isspace():
#         # inner loop: print chars of this word until next whitespace
#         for j in range(i, n):
#             if s[j].isspace():
#                 break
#             print(s[j], end='')
#         print()


# rainbow = ['Red', 'Orange', 'Yellow', 'Green', 'Blue', 'Indigo', 'Violet']

# for i in range (len(rainbow)):
#     if rainbow[i] == "Red":
#         rainbow[i] = "Crimson"
#     elif rainbow[i] == "Blue":
#         rainbow[i] = "Azure"
        
       
# print(rainbow)

# colors = ['red', 'orange', 'yellow', 'green', 'blue', 'purple', 'brown', 'magenta']
# del colors[2]
# del colors[6]

# print(colors)





# arr = [5, 7, 6, 16, 14, 2, 1, 15, 9, 14, 10, 2, 12, 6, 14, 12, 6, 5, 14, 8, 12, 10, 10, 8, 5, 1, 11, 10, 10, 16, 8, 0, 16, 4, 11, 10, 14, 3, 6, 2]
# print(len(arr))
# print(arr[-1])
# print(arr[::-1])
# if 5 in arr and 17 in arr:
#     print("YES")
# else:
#     print("NO")
# #print(arr[1:-1])
# arr.pop(0)
# arr.pop(-1)
# print(arr)

# num = int(input())

# list = []

# for i in range(num):
#     word = input()
#     list.append(word)

# print(list)


# alphabet = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
# new_alphabet = []
# count = 1

# for i in range(len(alphabet)):
#     x = alphabet[i] * count
#     new_alphabet.append(x)
#     count += 1
    
# print(new_alphabet)



# num = int(input())

# list = []

# for i in range(1,num+1):
#     if num % i == 0:
#         list.append(i)

# print(list)




# num = int(input())
# list = []
# list1 = []

# for i in range(num):
#     num1 = int(input())
#     list.append(num1)
# for i in range(len(list)):  
#     if i == len(list)-1: #len counts from 1, i count from 0, thats why we have to substract 1 for it to work
#         break
#     else:
#         x= list[i] + list[i+1]
#         list1.append(x)
# print(list1)
    
    


# num = int(input())

# list = []

# for i in range(num):
#     num1 = int(input())
#     list.append(num1)

# for i in list:
#     if i % 2 == 0:
#         list.remove(i)
#     else:
#         continue

# print(list)



#QUESTION 12 LIST METHODS PART 1

# num = int(input())
# list = []

# for i in range(num):
#     word = input()
#     list.append(word)
# num1 = int(input())

# for i in range(len(list)):
#     if len(list[i]) < num1:
#         continue
#     else:
#         print(list[i][num1], end="")



# num = int(input())
# list = []  # keeping your variable name, though it shadows the built-in

# for i in range(num):
#     word = input()
#     list.append(word)

# num1 = int(input())  # assumed 0-based index, like in your original

# for i in range(len(list)):
#     if list[i] is None or num1 < 0 or num1 >= len(list[i]):
#         continue
#     else:
#         print(list[i][num1], end="")





#QUESTION 13 LIST METHODS PART 1

# num = int(input())

# list1 = []
# list2 = []

# for i in range(num):
#     word = input()
#     list1.append(word)

# for i in range(len(list1)):
#     x = list1[i]
#     for j in range(len(x)):
#         list2.append(x[j])
# print(list2)





# STRING METHODS QUESTION 14 07.10.2025



# nums = "1 2 3 2 1 1 3"
# nums = nums.split()
# print(nums)

# list = []
# count= 0

# for i in range(len(nums)):
#     for j in nums:
#         if nums[i] == j:
#             count += 1
#         else:
#             continue
        

    
# print(list)
# print(count)


# nums = input().split()

# seen = []
# pairs = 0

# for x in nums:
#     if x in seen:
#         pairs += seen.count(x)   # add the number of previous occurrences
#     seen.append(x)

# print(pairs)



# string = "aaaabbc"

# list = []
# count = 0

# for i in string:
#     if i in list:
#         count = count + list.count(i)
#     list.append(i)

# print(list)
# print(count)

#QUESTION 17 STRING METHODS

# sent = input()
# sent = list(sent)
# count = 0

# for i in sent:
#     if i.isnumeric():
#         count += 1

# print(count)


# alphabet = list(map(chr, range(65, 91))) #i googled it !!!!!!

# letter = input()
# x = alphabet.index(letter)
# if x+1 >= 25:
#     print("No more letters")
# else:
#     print(alphabet[x+1])
    
    
#NESTED LOOPS QUESTION 3

# sent = "By the sea, a green oak tree, a golden chain on that oak"

# for i in range(len(sent)):
#     if sent[i] == " ":
#         print()
#     else:
#         print(sent[i], end="")

n = int(input())

for i in range(1, n + 1):
    # ascending: 1..i
    for j in range(1, i + 1):
        print(j, end="")
    # descending: i-1..1
    for j in range(i - 1, 0, -1):
        print(j, end="")
    print()

    