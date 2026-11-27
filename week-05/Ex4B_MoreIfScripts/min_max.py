'''Lab 4
1. Create a script named min_max.py that displays both the smallest and then the
largest of three numbers.
Name your variables a, b, and c and assign them values. Then use if/else statements
to determine and display the answer.
Be sure to test your script using an assortment of different values in your variables, so
that you look at a variety of different number combinations.
'''

a = int( input ("Enter a 1st number:"))
b = int (input ("Enter a 2nd number:"))
c =  int (input ("Enter a 3rd number:"))

if a <= b and a <= c:
    print ("Smallest : {a}")
elif b <= a and b <= c:
    print ("Smallest : {b}")
else:
    print ("Smallest: {c}")

if a >= b and a >= c:
    print ("Largest : {a}")
elif b >= a and b >= c:
    print ("Largest : {b}")
else:
    print ("Largest: {c}")