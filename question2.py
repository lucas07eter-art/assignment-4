n=int(input("Enter a number: "))

check=True

if n<=1:
 check=False
else:
 for i in range(2,n):
  if n%i==0:
   check=False
   break

if check:
 print("This is a prime number")
else:
 print("This is not a prime number")