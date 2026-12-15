#Q1. Movie Ticket Booking System (Easy – 5 Marks)
#Create a Python program for a movie ticket booking system.

try:
    name=input("Enter Customer Name:")
    tickets=int(input("Enter Number of Tickets:"))
    price=float(input("Enter Ticket Price:"))
    if name== "":
       print("Error:Customer name should not be empty")
    elif tickets<=0:
       print("Error :Enter Number of tickets greater than 0")
    elif price<=0:
       print("Error: Enter Ticket price greater than 0")
    else:
       total=tickets*price
    print("Customer Name:",name)
    print("Total Ticket Cost:",total)
except ValueError:
    print("Error:Invalid Input Type!")
finally:
    print("Code Completed")
