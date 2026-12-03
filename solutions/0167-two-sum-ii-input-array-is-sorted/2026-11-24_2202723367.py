class Solution(object):
    def twoSum(self, numbers, target):
        r = len(numbers) - 1
        l = 0

        while l < r:
            summ = numbers[l] + numbers[r]
            if summ == target:
                return [l+1,r+1]

            elif summ > target:
                r -= 1

            else: 
                l += 1
        
        return []