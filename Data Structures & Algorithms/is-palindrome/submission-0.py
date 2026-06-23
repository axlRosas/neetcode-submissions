class Solution:
    def isPalindrome(self, s: str) -> bool:
        s_clean = re.sub(r'[^a-zA-Z0-9]', '', s).lower()
        for i in range(len(s_clean)):
            if s_clean[i] != s_clean[len(s_clean)-1-i]:
                return False
        
        return True

        