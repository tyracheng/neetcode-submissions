class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map_ = {} # number, index 

        for i in range(len(nums)):
            num = target - nums[i]
            if (num in map_) and (map_[num] != i):
                return [min(map_[num], i), max(map_[num], i)]
            map_[nums[i]] = i

        return []

        
        