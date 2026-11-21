def InsertZeroAfterEveryElement(arr:list[int])->list[int]:
    result=[]
    for x in arr:
        if len(result)>=len(arr):
            break
        result.append(x)
        if len(result)<len(arr):
            result.append(0)
    return result
arr=list(map(int,input("Enter number:").split(",")))
print(InsertZeroAfterEveryElement(arr))        