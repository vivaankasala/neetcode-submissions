class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic={}
        for s in strs:
            sortedstr=''.join(sorted(s))
            if sortedstr in dic:
                dic[sortedstr].append(s)
            else:
                dic[sortedstr]=[]
                dic[sortedstr].append(s)
        return list(dic.values())
                

