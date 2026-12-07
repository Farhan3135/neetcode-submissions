class Solution:

    def encode(self, strs: List[str]) -> str:
        key = "h"
        strss = ""
        for s in strs:
            run = 0
            for l in s:
                strss +=l
                run+=1
            key += str(run)
            key+="#"
        
        print(strss+key)
        return strss+key

    def decode(self, s: str) -> List[str]:
        key = ""
        for i in range(len(s)-1,-1,-1):
            if s[i] == 'h':
                key = s[i+1:]
                string = s[0:i]
                break
        
        p = 0

        num = ""
        start = 0
        end = 0
        final = []
        while p<=len(key)-1:
            if key[p] == "#":
                end+=int(num)
                final.append(string[start:end])
                start = end
                p+=1
                num = ""
                
            else:
                num+=key[p]
                p+=1


        return final