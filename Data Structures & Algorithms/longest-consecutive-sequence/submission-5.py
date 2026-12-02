class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        longestSequence = 0 
        for value in nums_set:
            # will be start of sequence IF its previous number doesnt exist on the set
            isStartOfSequence = value-1 not in nums_set

            # when is a start of sequence
            # verify all existing subsequent numbers and compare if biggest sequence
            if isStartOfSequence:
                sequence = 1
                nextNum = value+1
                while nextNum in nums_set:
                    sequence+=1
                    nextNum+=1
                
                longestSequence = max(longestSequence, sequence)
            
        return longestSequence

        # return longestSequence




