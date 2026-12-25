class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        combined = []
        for i in range(len(position)):
            combined.append([position[i], speed[i]])
        
        combined.sort(key = lambda x: x[0])

        stack = []
        for i in range(len(position) - 1, -1, -1):
            if stack:
                # calculating the time to get to the end
                stackTime = (target-stack[-1][0]) / stack[-1][1]
                curTime = (target-combined[i][0]) / combined[i][1]

                if curTime <= stackTime:
                    continue
                else:
                    stack.append(combined[i])
            else:
                stack.append(combined[i])
        
        return len(stack)