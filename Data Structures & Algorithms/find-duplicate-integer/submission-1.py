class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        fast = 0
        slow = 0
        slow = nums[slow]
        fast = nums[fast]
        fast = nums[fast]
        while slow!= fast:
            
            slow = nums[slow]
            fast = nums[fast]
            fast = nums[fast]
        
        main = 0 

        while main!=slow:
            main = nums[main]
            slow = nums[slow]
        
        return main
        

        