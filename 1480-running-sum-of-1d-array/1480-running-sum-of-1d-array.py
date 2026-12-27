class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        sum_list=[]
        total=0
        for num in nums:
            total+=num
            sum_list.append(total)
        return sum_list

        
            
