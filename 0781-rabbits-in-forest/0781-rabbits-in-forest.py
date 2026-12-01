class Solution:
    def numRabbits(self, answers: List[int]) -> int:
        count=Counter(answers)
        res=0
        for i in count:
            while(count[i]>0):
                temp=i+1
                res+=temp
                count[i]-=temp
        return res