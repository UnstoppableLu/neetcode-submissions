class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        output = []
        pre=[1] * len(nums)

        prefix = 1
        for i in range(len(nums)):
            pre[i] = prefix
            prefix *= nums[i]
        #print(pre)


        post = [1]*len(nums)
        postfix = 1
        for i in range(len(nums) -1,  -1, -1):
            post[i] = postfix
            postfix *= nums[i]
        #print(post)

        for i in range(len(nums)):
            output.append(pre[i]*post[i])
        return output
