class Solution(object):
    def findNumbers(self, nums):
        self.nums = nums 
        output = 0
        for i in self.nums:
            number = i 
            digits = 0
            
            while number > 0:
                number = number // 10
                digits += 1

            if digits % 2 == 0:
                output += 1
        
        return output

solution = Solution()
print(solution.findNumbers([12, 345, 2, 6, 7896]))





