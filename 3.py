class InvalidAgeError(Exception):  #user define expection
    pass
age=15
try:
    if age < 18:
        raise InvalidAgeError("Enter Age must be 18 or older")
       
except ValueError as e:
    print("Error:",e)
else:    
    print("Program completed")
finally:
   print("Its done")
