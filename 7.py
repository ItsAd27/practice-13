# arr= [5,3,8,1,2]
# n= len(arr)
# for i in range(n):
#     for j in range(n+i+1):
#         if arr[i] < arr[j+1]:
#             arr[i], arr[j+1] = arr[j+1], arr[i]
# print("sorted number:" ,arr)

# arr= [12,32,22,99,74,51]
# # num =int(input("Enter the number"))
# n = len(arr)
# for i in range(n):
#     for j in range(n-i-1):
#         if arr[j] > arr[j+1]:
#             arr[j] ,arr[j+1] = arr[j+1] ,arr[j]
            

# print("sorted num",arr)


#    linear search

#  Write a Python program to search for 30 using Linear Search.

arr = [10, 20, 30, 40, 50]
key = 30
for i in range(len(arr)):
    if arr[i] == key:
        print("element found at index:", i)
        break
else:
    print("element not found")