class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Create a dictionary : key is the number and value is its frequency
        count = {} #key is the number and value is its frequency
        #{1:1, 2:2, 3:3}
        for n in nums:
            count[n] = 1 + count.get(n, 0)

        # use a frequency array to keep track of repititions
        freq_arr = [[] for i in range(len(nums) + 1)]
        # [[], [], [], [], [], [], [], []]
        for i in count:
            freq_arr[count[i]].append(i) 
            #itr1: [[], [1], [], [], [], [], []] 
            #itr2: [[], [1], [2], [], [], [], []]     
            #itr3: [[], [1], [2], [3], [], [], []]

        
        # travel the array from the highest index backwards and add high frequency values
        # freq_arr [[], [1], [2], [3], [], [], []]
        res = []
        for i in range(len(freq_arr) - 1, -1, -1):
            for j in freq_arr[i]:
                res.append(j)
                if len(res) == k:
                    return res


        