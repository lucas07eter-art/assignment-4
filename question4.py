def sumNumbers(list1):
 total=0
 for i in list1:
  total=total+i
 return total

nums=[3,5,7,9]
answer=sumNumbers(nums)

print("The sum is:",answer)