#Lab 2
#Sorting numbers
#Github test 3
## Ask the user to enter three numbers.


a=int(input("Number 1="))
b=int(input("Number 2="))
c=int(input("Number 3="))

##Print Input Numbers
print(f"a={a}  b={b}  c={c}")

numbers=[a,b,c]
print(f"Inputs={numbers}")


##Sort and print values
numbers.sort()
print(f"Sorted={numbers}")
