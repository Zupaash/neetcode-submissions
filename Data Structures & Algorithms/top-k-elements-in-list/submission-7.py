class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        # count frequencies

        freq = {}

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        # sort them? 

        sorted_freq = dict(sorted(freq.items(), key=lambda item: item[1], reverse=True))
        
        # print top k ones 

        most_freq = []
        count = 0

        for key, value in sorted_freq.items():
            if count == k:
                break
            most_freq.append(key)
            count += 1

        return most_freq

        

            

