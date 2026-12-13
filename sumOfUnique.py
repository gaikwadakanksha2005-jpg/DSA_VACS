def sumOfUnique(nums:list[int])->int:
    total=0
    for num in nums:
        if nums.count(num)==1:
            total+=num
    return total
nums=list(map(int,input("Enter Number:").split(",")))
print(sumOfUnique(nums))        