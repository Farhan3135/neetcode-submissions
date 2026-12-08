class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        fast = 0
        slow = 0
        
        while fast == 0 or fast!=slow:
            fast = nums[fast]
            fast = nums[fast]
            slow = nums[slow]
        
        main = 0

        while main!= slow:
            slow = nums[slow]
            main = nums[main]
        
        return main

        