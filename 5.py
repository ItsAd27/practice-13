
def rotateArray(arr: List [int], r: int) -> List[int]:
    # Write your solution here
    n = len(arr)
    if n == 0:
        return arr

    r %= n
    if r == 0:
        return arr

    arr[:] = arr[-r:] + arr[:-r]
    return arr