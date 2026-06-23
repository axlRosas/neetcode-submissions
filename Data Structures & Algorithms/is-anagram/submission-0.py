class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_list = [x for x in s ]
        t_list = [x for x in t]
        s_list.sort()
        t_list.sort()
        if len(s) != len (t):
            return False
        for i in range(len(s)):
            if s_list[i]!=t_list[i]:
                return False
        return True
            