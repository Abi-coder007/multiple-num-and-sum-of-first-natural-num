# # m = int(input("Enter the number: "))
# m = 5
# for i in range(1,11):
#     # print(i,"*",i * m)
#     print(f"{i} * {m} = {i * m}")
#

'''
o/p
1 * 5 = 5
2 * 5 = 10
3 * 5 = 15
4 * 5 = 20
5 * 5 = 25
6 * 5 = 30
7 * 5 = 35
8 * 5 = 40
9 * 5 = 45
10 * 5 = 50
'''

n = int(input("Enter a number: "))

sum = 0
for i in range(1, n+1):
    sum = sum + i

print("Sum =", sum)

'''
o/p
Enter a number: 10
Sum = 55
'''
