class Solution:
    def successfulPairs(self, spells: list[int], potions: list[int], success: int) -> list[int]:
        potions.sort()
        pairs=[]
        for spell in spells:
            low=0
            high=len(potions)
            while low <high:
                mid=(low+high)//2
                if potions[mid]*spell >= success:
                    high=mid
                else:
                    low=mid+1
            pairs.append(len(potions)-low)
        return pairs