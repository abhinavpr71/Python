nums = [1,2,1]


def getConcatenation(nums):
   for i in range(len(nums)):
          nums.append(nums[i])
          
   ans = nums

   return ans

print(getConcatenation(nums))