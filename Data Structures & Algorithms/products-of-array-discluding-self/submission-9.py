class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res=[]
        prod=1
        zero_count=0
        for num in nums:

            if num==0:
                zero_count+=1
                pass
                
            else:
                prod*=num
        if zero_count>1:
            return [0] * (len(nums))
        for num in nums:
            if zero_count==1 and num !=0:
                res.append(int(0))
            elif num==0:
                res.append(int(prod))
            else: 
                res.append(int(prod/num))
        return res