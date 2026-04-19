class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operations = "+-*/"
        stack = []
        for token in tokens:
            if token in operations:
                operand2 = stack.pop()
                operand1 = stack.pop()

                match token:
                    case '+':
                        stack.append(operand1 + operand2)
                    case '-':
                        stack.append(operand1 - operand2)
                    case '*':
                        stack.append(operand1 * operand2)
                    case '/':
                        stack.append(int(operand1 / operand2))
            
            else:
                stack.append(int(token))
        
        return stack.pop()