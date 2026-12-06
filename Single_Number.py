# diyelim ki nums 3,2,3
# once 3ve 2 seen e eklendi de

class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        seen = set()
        for num in nums:
            if num in seen: #henuz liste bos oldugundan bu false donucek
                seen.remove(num) #sonra if num in seen tru ew donunce 
# seen.remove(num) diyince diger 3 te gitti bu sefer 3 hic var olmamis gibi oldu
            else:
                seen.add(num) #liste bos oldugundan bu sayiyi gidip gorulduye ekliyoruz
        return list(seen[0])
