numbers=[]

while True:
 x=input("Enter number (blank to stop): ")
 if x=="":
  break
 numbers.append(int(x))

numbers.sort()
numbers.reverse()

print("Top 5 numbers:")
for i in range(5):
 if i<len(numbers):
  print(numbers[i]