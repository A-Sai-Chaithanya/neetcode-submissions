class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        short_str = strs[0]
        for st in strs:
            if len(st) <= len(short_str):
                short_str = st

        prefix = short_str
        for i in range(len(short_str)):
            for st in strs:
                if st[i] != short_str[i]:
                    return prefix[:i]
        return prefix
                
            
