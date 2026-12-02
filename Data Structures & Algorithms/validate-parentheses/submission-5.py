
class Solution:
    def isValid(self, s: str) -> bool:
        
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
        
        return not t
