class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + "#"+s


        return res

    def decode(self, s: str) -> List[str]:
        res=[]
        i=0

        while i <len(s):
            j=i
            while s[j] != "#":
                j+=1
            length = int(s[i:j])   ## extracting length 

            res.append(s[j+1 : j+1+length])

        ## s[j+1 : j+1+length] 
        ##j+1 : starting index immediately after #
        ##j+1+length : ending index, which python excludes 

        ##s[start:end ] extracts the characters between those positions 

            i=j+1+length ## tracks the starting position of next encoded segment 

        return res
