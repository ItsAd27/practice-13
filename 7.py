arr= [5,3,8,1,2]
n= len(arr)
for i in range(n):
    for j in range(n+i+1):
        if arr[i] < arr[j+1]:
            arr[i], arr[j+1] = arr[j+1], arr[i]
print("sorted number:" ,arr)

#
            

# print("sorted num",arr)


#    linear search

#  Write a Python program to search for 30 using Linear Search.

# arr = [10, 20, 30, 40, 50]
# key = 30
# for i in range(len(arr)):
#     if arr[i] == key:
#         print("element found at index:", i)
#         break
# else:
#     print("element not found")


# arr = [5, 10, 15, 20, 25]
# key = int(input ("Enter the number :"))
# for i in range(len(arr)):
#     if arr[i] == key:
#         print("element found at index:", i)
#         break
# else:
#     print("element not found") 

# arr = [80, 20, 45, 10, 60, 30]
# num = int(input("Enter the num:"))
# for i in range(len(arr)):
#     if arr[i] == num:
#         print("element found at index:", i)
#         break 
# else:
#     print("element not found")

# Write a Python program to search for "Anuj" in the given list.
# students = ["Rahul", "Amit", "Sneha", "Samyak", "Priya"]
# num = (input("enter the name of student:"))
# for i in range(len(students)):
#     if students[i] == num:
#         print("student found at index:", i)
#         break
# else:

    # print("student not found")

# def Bubble_Sort(arr):
#     n = len(arr)
#     for i in range(n):
#         for j in range(0, n-i-1):
#             if arr[j] > arr[j+1]: 
#          arr[j], arr[j+1] = arr[j+1], arr[j]
#       
#

#  print(" not sorted array:", arr) 

#     # return arr

#linear search
# arr=[3144,15,91, 92, 65, 35, 89]
# num = int(input("enter the number"))
# for i in range (len(arr)):
#     if len[arr] == num:
#         print(" soreted elemet in the index: ", i)
#         break
#     else:
#         print("element not found")
              
# arr[]
# num=