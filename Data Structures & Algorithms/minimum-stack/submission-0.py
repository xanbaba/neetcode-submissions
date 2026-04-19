class MinStack:

    def __init__(self):
        self._stack = []
        self._min = math.inf

    def push(self, val: int) -> None:
        self._stack.append( (val, self._min) )
        self._min = min(val, self._min)

    def pop(self) -> None:
        top = self._stack.pop()
        self._min = top[1]

    def top(self) -> int:
        return self._stack[-1][0]

    def getMin(self) -> int:
        return self._min