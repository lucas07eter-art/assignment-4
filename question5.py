def removeOdd(list1):
 newList=[]
 for i in list1:
  if i%2==0:
   newList.append(i)
 return newList

numbers=[1,2,3,4,5,6,7]

result=removeOdd(numbers)

print("Original list:",numbers)
print("After removing odd numbers:",result)
