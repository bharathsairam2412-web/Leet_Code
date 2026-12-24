class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        left,right=0,len(nums)-1
        ans = [0]*len(nums)
        k=len(nums)-1
        while left<=right:
            p1 = nums[left] ** 2
            p2 = nums[right] ** 2
            if p1>p2:
                ans[k] = p1
                k-=1
                left+=1
            else:
                ans[k]=p2
                k-=1
                right-=1
        return ans
        
        