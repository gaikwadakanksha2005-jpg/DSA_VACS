def largeOfThree(a:int,b:int,c:int)->int:
    if a>=b and a>=c: #check if condition if a is greater than and equal to b and c its return a if not go to elif block
        return a    
    elif b>=a and b>=c: ##check elif condition if b is greater than and equal to a and c its return a if not go to else block
        return b  
    else:
        return c #both condition are not true return else block
a=int(input("Enter 1st Number:"))
b=int(input("Enter 2nd Number:"))
c=int(input("Enter 3rd Number:"))
print(largeOfThree(a,b,c))    
