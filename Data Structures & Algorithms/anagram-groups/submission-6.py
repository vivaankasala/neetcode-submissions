class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic={}
        for s in strs:
            sortedstring=''.join(sorted(s))
            if sortedstring in dic:
                dic[sortedstring].append(s)
            else:
                dic[sortedstring]=[]
                dic[sortedstring].append(s)
        return list(dic.values())
