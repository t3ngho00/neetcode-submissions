class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        characters = {}
        left = 0
        right = 0
        maxf = 0
        max_length = 0
        
        while right < len(s):
            # Count the current character
            char = s[right]
            characters[char] = characters.get(char, 0) + 1
            maxf = max(maxf, characters[char])
            
            # If the window is invalid, shrink from the left
            if right - left + 1 - maxf > k:
                characters[s[left]] -= 1
                left += 1
            
            # Update the maximum window size
            max_length = max(max_length, right - left + 1)
            right += 1
        
        return max_length