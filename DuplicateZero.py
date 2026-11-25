def duplicateZero(arr:list[int])->list[int]:
    result=[]
    for num in arr:
        if len(result)>=len(arr):
            break
        if num==0:
            result.append(0)
            if len(result)<len(arr):
                result.append(0)
        else:
                result.append(num)
    return result       
arr=list(map(int,input("Enter List").split(",")))   
print(duplicateZero(arr))  