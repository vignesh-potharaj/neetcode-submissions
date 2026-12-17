class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        if len(nums) <= 1:
            return nums[0]
        sorted(nums)
        count = {}
        for i in range(len(nums)):
            if nums[i] in count:
                count[nums[i]] +=1
                if count.get(nums[i]) > len(nums)//2:
                    return nums[i]
            else:
                count.setdefault(nums[i], 1)           
                