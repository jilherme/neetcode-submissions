class Solution {
    /**
     * @param {number[]} nums
     * @return {number}
     */
    longestConsecutive(nums: number[]): number {
        const numsSet = new Set(nums); // verificar se numero anterior da sequencia existe
        let longestSequence = 0;
        // percorrer array
        for (const num of numsSet) {
            // verificar se é inicio de sequencia (!set.has(num-1))
            const isStartOfSequence = !numsSet.has(num - 1);
            // se for inicio de sequencia, enquanto houver prox numero da sequencia
            // adicionar ao contador local e remover do Set
            let sequence = 1;
            let nextSequenceNum = num+1
            
            if (isStartOfSequence) {
                // while has next num of the sequence in the loop, sum
                while (numsSet.has(nextSequenceNum)) {
                    sequence++
                    numsSet.delete(nextSequenceNum)
                    nextSequenceNum++
                }
                
            }
            if (sequence > longestSequence) longestSequence = sequence;
        }

        return longestSequence;
    }
}
