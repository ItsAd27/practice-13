#bubble sort.py
# arr[67,2,94,22,100]
# n = len(arr)
# for i in range(n):
#     for j in range(0,n-i-1):


# arr = [5, 3, 4, 1, 2]

# n = len(arr)

# for i in range(n):

#     for j in range(0, n-i-1):

#         if arr[j] > arr[j+1]:
# -----==--
#             arr[j], arr[j+1] = arr[j+1], arr[j]

# print("Sorted Array:", arr)





# bubble sort

# arr = [22, 33, 99, 11 , 98, 77]
# n = len(arr)
# for i in range(n):
#     for j in range(0, n-i-1):
#         if arr[j] > arr[j+1]:
#             arr[j], arr[j+1] = arr[j+1], arr[j]
# print("bubble sort:",arr)


# selection sort 
arr[12,43,99,18,27,52]
n = len(arr)
for i in range(n):
    min_index = i
for j in range(n,i+1):
    if arr[j] < arr[min_index]:
        min_index = j






arr = [64, 25, 12, 22, 11]

n = len(arr)

for i in range(n):

    min_index = i

    for j in range(i+1, n):

        if arr[j] < arr[min_index]:
            min_index = j

    arr[i], arr[min_index] = arr[min_index], arr[i]

print("Sorted Array:", arr)

    


 