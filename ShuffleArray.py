def shuffleArray(arr, n):
    result = []
    for i in range(n):
        result.append(arr[i])
        result.append(arr[i + n])
    return result


arr = list(map(int, input("Enter Enters:").split(",")))

n = len(arr) // 2
print(shuffleArray(arr, n))