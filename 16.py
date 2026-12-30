# def rotateArray(arr: list[int],r:int) -> list[int]:
#     n = len(arr)
#     if n == 0:
#         return arr
#     r %= n
#     if r == 0:
#         return arr

#     arr[:] = arr[-r:]+ arr[:-r]
#     return arr
# def rotateArray(arr: List[int], r: int) -> List[int]:
#     n = len(arr)
#     if n == 0:
#         return arr

#     r %= n
#     if r == 0:
#         return arr

#     arr[:] = arr[-r:] + arr[:-r]
#     return arr
arr= [21,43,25,66,81,48]
num=int(input("Enter the number:"))
for i in range(len(arr)):
    if arr[i] == num:
        print("sorted number:", i)
        break
else:
    print("sorted num not found:")