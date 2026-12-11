class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        times = []
        pairs = [(p,s) for p,s in zip(position,speed)]
        pairs.sort(key=lambda x: x[0], reverse=True)
        for p,s in pairs:
            time = (target-p)/s
            times.append(time)
            if len(times) > 1 and (times[-1] <= times[-2]):
                times.pop()
        return len(times)
            
        