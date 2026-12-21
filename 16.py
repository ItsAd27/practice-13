# def rotateArray(arr: list[int],r:int) -> list[int]:
#     n = len(arr)
#     if n == 0:
#         return arr
#     r %= n
#     if r == 0:
#         return arr

#     arr[:] = arr[-r:]+ arr[:-r]
#     return arr
def rotateArray(arr: List[int], r: int) -> List[int]:
    n = len(arr)
    if n == 0:
        return arr

    r %= n
    if r == 0:
        return arr

    arr[:] = arr[-r:] + arr[:-r]
    return arr
