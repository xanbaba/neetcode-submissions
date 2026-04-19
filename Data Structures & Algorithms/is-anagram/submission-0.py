class Solution:
  def isAnagram(self, s: str, t: str) -> bool:
    if len(s) != len(t):
      return False
    
    s_seen_count = {}
    t_seen_count = {}

    for c in s:
      if c not in s_seen_count:
        s_seen_count[c] = 0
        continue
      
      s_seen_count[c] += 1

    for c in t:
      if c not in t_seen_count:
        t_seen_count[c] = 0
        continue
      
      t_seen_count[c] += 1
    
    return s_seen_count == t_seen_count