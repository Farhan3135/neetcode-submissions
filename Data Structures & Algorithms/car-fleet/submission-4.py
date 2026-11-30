class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        data = [[position[i],(target-position[i])/speed[i]] for i in range(len(position))]

        data = sorted(data)

        for i in range(len(data)):
            pos, time = data[i]
            if not stack or stack[-1][1]>time:
                pass
            else:
                while stack and stack[-1][1]<=time:
                    stack.pop()

            stack.append(data[i])
        print(stack)
        return len(stack)
                
        