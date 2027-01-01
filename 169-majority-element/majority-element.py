class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        # freq={}
        # n=len(nums)
        # for num in nums:
        #     freq[num]=freq.get(num,0)+1
        #     if freq[num]>n/2:
        #         return num
        curr=nums[0]
        cnt=0
        for num in nums:
            if cnt==0:
                curr=num
            if curr==num:
                cnt+=1
            else:
                cnt-=1
           
        return curr
