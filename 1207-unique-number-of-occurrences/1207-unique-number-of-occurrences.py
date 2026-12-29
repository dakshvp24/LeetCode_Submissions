from collections import defaultdict
class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:

        counts=defaultdict(int)
        for num in arr:
            counts[num]+=1
        occurs=list(counts.values())
        return len(occurs)==len(set(occurs))

        