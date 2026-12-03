class Solution:

    def is_int(self,s: str) -> bool:
        try:
            int(s.strip())
            return True
        except (ValueError, TypeError):
            return False

    def evalRPN(self, tokens: List[str]) -> int:

        num = []

        for t in tokens:
            
            if t == '+':
                num.append(num.pop() + num.pop())
            elif t == '-':
                num.append(-(num.pop() - num.pop()))
            elif t == '*':
                num.append(num.pop() * num.pop())
            elif t == "/":
                a = num.pop()
                b = num.pop()
                num.append(int(b/a))
            else:
                num.append(int(t))
        
        return num[0]


        