
class Solution:
    def isValid(self, s: str) -> bool:
        if s == "":
            return True
        
        if len(s) % 2 == 1:
            return False
        
        parentheses = {']':'[','}':'{',')':'('}

        t = []

        for c in s:
            if c not in parentheses:
                t.append(c)
            else:
                if t:
                    if t[-1] != parentheses[c]:
                        return False
                    t.pop()
                else:
                    t.append(c)
        
        return len(t) == 0
