class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = {}
        for st in strs:
            count_arr = [0] * 26
            for ch in st:
                count_arr[ord(ch) - ord('a')] += 1
            if tuple(count_arr) not in res:
                res[tuple(count_arr)] = []
            res[tuple(count_arr)].append(st)
        return list(res.values())