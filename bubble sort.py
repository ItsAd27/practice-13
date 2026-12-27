#bubble sort.py
# arr[67,2,94,22,100]
# n = len(arr)
# for i in range(n):
#     for j in range(0,n-i-1):












arr=[88,22,98,11,64,36]
n = len(arr)
for i in range(n):
    for j in range(0,n-i-1):
        if arr[j] > arr[j+1]:
            arr[j], arr[j+1] = arr[j+1], arr[j]
            
print("Sorted array:",arr)

