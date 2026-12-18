def leftShift(arr:list[int],K:int)->list[int]:
    n=len(arr)
    result=[]

    if K>n:
        K=n

    for i in range(K,n):
        result.append(arr[i])
    return result
arr=[10,20,30,40,50]
K=2
print(leftShift(arr,K))    
