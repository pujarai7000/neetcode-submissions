class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
      
      ## between two strings s and t 
      ## return true if anagram 
      ## otherwise false 


      countS={}

      for a in s :
        if a not in countS:
            countS[a]=1
        else:
            countS[a]+=1

      countT={}

      for b in t:
        if b not in countT:
           countT[b]=1
        else:
           countT[b]+=1


      if countS==countT:
           return True 
      else:

           return False


    

## time complexity =O(n)
##space complexity =O(n)