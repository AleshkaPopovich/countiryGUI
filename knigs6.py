# num = int(input())

# alphabet = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
# new_alphabet = []
# for i in range(1, num+1):
#     new_alphabet.append(alphabet[i-1])
    
# print(new_alphabet)




# l = ["Python", "C+", "C++", "Java"]
# l[1] = "x"
# print(l)

# print(min(l))

# total = 0 
# for i in range(len(l)):
#     total = total + len(l[i])
    
# print(total)

# print([7,8]*3)
# print([0]*3)





# l = []

# for i in range(10):
#     num = int(input())
    

#     if num < 0 and num != -100:
#         continue
#     elif num == 100:
#         break
#     else:
#         l.append(num)
        
#     print(l)



# l =[4,6,7,9,78,3,32,4,23]

# for i in range(len(l)):     #mid term SHI
#     l[i] =  l[i]**2
# for i in range(len(l)):
#     print(l[i])
# print(l)


l =[4,6,7,9,78,3,32,4,23]

for i in range (len(l)+1):
    if l[i] > l[i+1]:
        l[i] = l[i]**3

print(l)