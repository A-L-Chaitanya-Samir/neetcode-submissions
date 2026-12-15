class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq ={}
        for num in nums:
            freq[num] = freq.get(num,0)+1
        result =[]

        for i in range(k):
            most_frequent =max(freq,key=freq.get)
            result.append(most_frequent)
            freq.pop(most_frequent)

        return result