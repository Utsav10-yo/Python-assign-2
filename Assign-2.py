x = int(input("Enter your Marks"))

if x <= 50 and x >= 41:
    print("Your grade is A")
elif x <= 40 and x >= 31:
    print("Your grade is B")
elif x <= 30 and x >= 21:
    print("Your grade is C")   
elif x <= 20 and x >= 11:
    print("Your grade is D")     
elif x <= 10 and x >= 0:
    print("Your grade is E")       
else:
    print("Invalid Input")
    
    
x = input("Enter your character")

if x == "p" or x == "P":
    print("The Value for character is 'Prepbytes'.")
elif x == "Z" or x == "z":
    print("The Value for character is 'Zenith'.")
elif x == "E" or x == "e":
    print("The Value for character is 'Expert coder'.")
elif x == "D" or x == "d":
    print("The Value for character is 'Data structure'.")
else:
    print("Invalid input")
                
x = int(input("Enter Your number"))
y = int(input("Enter Your number"))
z = int(input("Enter Your number"))
if x > y and x > z:
    print("X is the largest number")
elif y > x and y > z:
    print("Y is the largest number")
elif x == y and y == z and x == z:
    print(-1)
else:
    print("Z is the greatest number")
    
x = int(input("Enter your number"))
y = int(input("Enter your number"))
z = int(input("Enter your number"))
#find second smallest digit
if x<y<z or z<y<x:
    print("Y") 
elif y<x<z or z<x<y:
    print("X")
else:
    print("Z")

A = float(input("Enter the measured Angle"))
B = float(input("Enter the measured Angle"))
C = float(input("Enter the measured Angle"))

if A+B+C!=180 or A<=0 or B<= 0 or C<= 0:
    print("Invalid Input")
   
elif A<90 and B<90 and C<90:
    print("Triangle is acute") 
elif A>90 or B>90 or C>90:
    print("Triangle is Obtuse")
else:
    print("Please try again")
       
      