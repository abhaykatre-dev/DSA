class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        # freq={}
        # n=len(nums)
        # for num in nums:
        #     freq[num]=freq.get(num,0)+1
        #     if freq[num]>n/2:
        #         return num
        curr=nums[0]
        cnt=1
        for i in range(1,len(nums)):
            if curr==nums[i]:
                cnt+=1
            else:
                cnt-=1
            if cnt==0:
                cnt+=1
                curr=nums[i]
        return curr
