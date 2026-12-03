
def average(nums):
  if nums == 0:
    raise ValueError('아무것도 없으면 평균을 구할수 없음')
  total = 0
  for num in nums:
    total = total + num
  return total/len(nums)