class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        holder = set()
        l = 0
        r = 0 
        maxlen = 0


        while r<len(s):
            if s[r] not in holder:
                holder.add(s[r])
                maxlen = max(maxlen, len(holder))
                r+=1
            else:
                while s[r] in holder:
                    holder.remove(s[l])
                    l+=1
                holder.add(s[r])
                maxlen = max(maxlen, len(holder))
                r+=1
        return maxlen
            
            
