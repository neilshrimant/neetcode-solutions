class Solution:
    def calPoints(self, operations: List[str]) -> int:
        ops = []
        result = 0

        for op in operations:
            if op == "+":
                first = ops[-1]
                second = ops[-2]
                ops.append(first + second)
            elif op == "D":
                first = ops[-1]
                ops.append(2 * first)
            elif op == "C":
                ops.pop()
            else:
                ops.append(int(op))
        return sum(ops)