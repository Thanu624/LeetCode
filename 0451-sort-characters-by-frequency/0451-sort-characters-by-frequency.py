class Solution:
    def frequencySort(self, s: str) -> str:
        freq = {}
        output = ""

        for ch in s:
            freq[ch] = freq.get(ch,0)+1

        sorted_char = sorted(freq,key= lambda x: freq[x],reverse = True)

        output = []

        for ch in sorted_char:
            output.append(ch*freq[ch])

        return "".join(output)

