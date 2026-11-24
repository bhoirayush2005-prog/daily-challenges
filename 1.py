def rotateArray(arr,r):
    n = len(arr)
    if n == 0:
        return []

    r = r % n

    return arr[-r:] + arr[:-r] if r > 0 else arr