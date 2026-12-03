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
            if t in set(['+','-','*','/']):
                if t == '+':
                    res = num.pop() + num.pop()    
                if t == '-':
                    res = -(num.pop() - num.pop())
                if t == '*':
                    res = num.pop() * num.pop()
                if t == "/":
                    a = num.pop()
                    b = num.pop()
                    res = b/a
                print(res)
                num.append(int(res))
            else:
                if self.is_int(t):
                    num.append(int(t))
        
        return num.pop()


        