class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numsSet = set(nums)
        longestSequence = 0 
        for value in numsSet:
            # will be start of sequence IF its previous number doesnt exist on the set
            isStartOfSequence = value-1 not in numsSet

            # when is a start of sequence
            # verify all existing subsequent numbers and compare if biggest sequence
            if isStartOfSequence:
                sequence = 1
                nextNum = value+1
                while nextNum in numsSet:
                    sequence+=1
                    nextNum+=1
                
                if sequence>longestSequence:
                    longestSequence = sequence
            
        return longestSequence

        # return longestSequence




