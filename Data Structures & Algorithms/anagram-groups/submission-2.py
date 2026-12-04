class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        store = defaultdict(list)
        for string in strs:
            num = [0]*26;
            for i in string:
                num[ord(i)-ord('a')]+=1
            store[tuple(num)].append(string)
        return list(store.values())