class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq={}
        ans=[]
        for bulb in bulbs:
            if bulb not in freq:
                freq[bulb]=1
            else:
                del freq[bulb]
        for keys,values in freq.items():
            if values==1:
                ans.append(keys)
        return sorted(ans)          
        