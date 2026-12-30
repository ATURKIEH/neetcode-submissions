class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        string_s = {}
        string_t = {}

        for letter in s:
            if letter in string_s:
                string_s[letter]+=1
            else:
                string_s[letter]=1
        for letter in t:
            if letter in string_t:
                string_t[letter]+=1
            else:
                string_t[letter]=1

        if string_s == string_t:
            return True
        else:
            return False