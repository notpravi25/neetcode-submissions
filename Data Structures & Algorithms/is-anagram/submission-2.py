class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
       freq={}
       preq={}
       m = list(s)
       n = list(t)
       for i in m:
        freq[i] = freq.get(i,0)+1
       for j in n:
        preq[j] = preq.get(j,0)+1
       if preq==freq:
        return True
       else:
        return False

