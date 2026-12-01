def sum_to(n) :
  if n == 1: 
    return 1
  
  total = n + sum_to(n-1)
  return total

print(sum_to(4))