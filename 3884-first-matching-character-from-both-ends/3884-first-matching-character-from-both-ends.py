class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        index=0
        last=len(s)-1
        ans=0
        while(index<=last):
            if s[index]==s[last-index]:
                return index
            index+=1
        return -1

