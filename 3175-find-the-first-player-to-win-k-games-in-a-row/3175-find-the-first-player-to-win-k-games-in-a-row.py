class Solution:
    def findWinningPlayer(self, skills: List[int], k: int) -> int:
        winner = 0
        count = 0
        for i in range(1,len(skills)):
            if skills[i] > skills[winner]:
                winner = i
                count = 1
            else:
                count += 1
            if count == k:
                return winner
        return winner
            
