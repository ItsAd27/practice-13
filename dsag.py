# sort using merge sort algorithm.

arr = [28, 17, 44, 5, 10, 81, 11]

def merge_sort(arr):   #create function.\

    if len(arr) > 1:          

        mid = len(arr) // 2                     # contain middle index

        left = arr[:mid]                #left take 28,11,44
        right = arr[mid:]                #right ake 5,10,81,11

        # Divide the array
        merge_sort(left)         #separate num 28    17 44
        merge_sort(right)          #5 10      81 11

        i = j = k = 0

        # Merge the two halves
        while i < len(left) and j < len(right):

            if left[i] < right[j]:
                arr[k] = left[i]      #comp samll num
                i += 1
            else:
                arr[k] = right[j]
                j += 1

            k += 1

        # Copy remaining elements from left
        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1

        # Copy remaining elements from right
        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1


# # Main Program

# arr = [28, 17, 44, 5, 10, 81, 11]

# print("Original Array:", arr)

merge_sort(arr)

print("Sorted Array:", arr) 
 