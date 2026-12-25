class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        need = {}
        for c in s1:
            need[c] = need.get(c, 0) + 1
        
        window = {}
        l = 0

        for r in range(len(s2)):
            if s2[r] not in need:
                window.clear()
                l = r + 1
                continue
            
            window[s2[r]] = window.get(s2[r], 0) + 1
            while window[s2[r]] > need[s2[r]]:
                window[s2[l]] -= 1
                l += 1

            if r-l+1 == len(s1):
                return True
        
        return False