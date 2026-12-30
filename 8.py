# arr=[12,43,55,87,98,14]
# key = int(input("Enter the num:"))
# for i in range (len(arr)):
#     if arr[i] == key:
#         print("Element found :", i)
#         break
# else:
#         print("element not found")



# arr=[12,43,55,87,98,14]
# n=len(arr)
# for i in range(n):
#     for j in range( 0,n-i-1 ):
#         if arr[j] > arr[j+1]:
#             arr[j], arr[j+1] = arr[j+1] , arr[j]

# print("num found at:", arr)
            # break
# else:
#             print("num not found")


# arr = [5, 3, 8, 2, 1]

# n = len(arr)

# for i in range(n):
#     for j in range(0, n-i-1):

#         if arr[j] > arr[j+1]:
#             arr[j], arr[j+1] = arr[j+1], arr[j]

# print("Sorted Array:", arr)



# 

# arr= []
# n= int(input("enter how many numer:"))
# for i in range(n):
#     num=int(input("enter the number:"))
#     arr.append(num)

# for i in range(n):
#         for j in range(0, n-i-1):
#             if arr[j] > arr[j+1]:
#                 arr[j], arr[j+1] = arr[j+1] ,arr[j]

# print(" sorted number:", arr)

# arr = []

# n = int(input("Enter how many numbers: "))

# for i in range(n):
#     num = int(input("Enter number: "))
#     arr.append(num)

# for i in range(n):
#     for j in range(n-i-1):
#         if arr[j] > arr[j+1]:
#             arr[j], arr[j+1] = arr[j+1], arr[j]

# print("Sorted Array:", arr)





arr = []
n = int(input("Enter how many numer :"))
for i in range(n):
    num = int(input("enter the num "))
    arr.append( num)

for i in range(n):
        
    for j in range(0, n-i-1):
         if arr[j] > arr[j+1]:
             arr[j] , arr[j+1] = arr[j+1] , arr[j]

print("sorted  number:", arr)

# arr = []

# n = int(input("Enter how many numbers: "))

# for i in range(n):
#     num = int(input("Enter number: "))
#     arr.append(num)

# for i in range(n):
#     for j in range(n-i-1):
#         if arr[j] > arr[j+1]:
#             arr[j], arr[j+1] = arr[j+1], arr[j]

# print("Sorted Array:", arr)