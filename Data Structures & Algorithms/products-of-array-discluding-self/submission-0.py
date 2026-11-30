class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pref = [1 for i in range(len(nums))]
        suff = [1 for i in range(len(nums))]
        for i in range(1,len(nums)):
            pref[i] = pref[i-1]*nums[i-1]
        for i in range(len(nums)-2,-1,-1):
            suff[i] = suff[i+1]*nums[i+1]

        final = [pref[i]*suff[i] for i in range(len(nums))]

        return final