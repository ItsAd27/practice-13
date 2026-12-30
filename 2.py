# Write a program to accept array elements from user and write a quick sort function to sort the array elements


 
# Quick Sort Function

# def quick_sort(arr):

#     if len(arr) <= 1:
#         return arr

#     pivot = arr[-1]

#     left = []
#     right = []

#     for i in arr[:-1]:

#         if i <= pivot:
#             left.append(i)
#         else:
#             right.append(i)

#     return quick_sort(left) + [pivot] + quick_sort(right)


# # Main Program

# n = int(input("Enter number of elements: "))

# arr = []

# for i in range(n):
#     num = int(input("Enter element: "))
#     arr.append(num)

# print("Original Array:", arr)

# sorted_arr = quick_sort(arr)

# print("Sorted Array:", sorted_arr)
#bubble sort    



           

# def quick_sort(arr):        #create fum

#     if len(arr) <= 1:         #condi stat
#         return arr

#     pivot = arr[-1]          #- last num

#     left = []             #store smal = 
#     right = []                #store gratr pivot

#     for i in arr[:-1]:            #sel all num except lat num
#         if i <= pivot:
#             left.append(i)
#         else:
#             right.append(i)          #comp num with pivot

#     return quick_sort(left) + [pivot] + quick_sort(right)


# n = int(input("Enter number of elements: "))

# arr = []

# for i in range(n):
#     num = int(input("Enter element: "))
#     arr.append(num)

# print("Original Array:", arr)

# result = quick_sort(arr)

# print("Sorted Array:", result)

# #  quck merge bubble linar binary .... ..searching sort..