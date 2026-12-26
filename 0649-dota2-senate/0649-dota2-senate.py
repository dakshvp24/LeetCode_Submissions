class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        dire=deque()
        radiant=deque()
        n=len(senate)
        for i in range(n):
            if senate[i]=="R":
                radiant.append(i)
            else:
                dire.append(i)
        while dire and radiant:
            r=radiant.popleft()
            d=dire.popleft()
            if r<d:
                radiant.append(r+n)
            else:
                dire.append(d+n)
        return "Radiant" if radiant else "Dire"
