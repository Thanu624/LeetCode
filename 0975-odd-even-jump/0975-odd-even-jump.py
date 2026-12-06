class Solution:
    def oddEvenJumps(self, arr: List[int]) -> int:
        n = len(arr)
        nxo, nxe = [n] * n, [n] * n
        dpo, dpe = [0] * (n + 1), [1] * (n + 1)
        sto, ste = [], []
        for i in sorted(range(n), key=lambda x: arr[x]):
            while sto and sto[-1] < i:
                nxo[sto.pop()] = i
            sto.append(i)
        for i in sorted(range(n), key=lambda x: -arr[x]):
            while ste and ste[-1] < i:
                nxe[ste.pop()] = i
            ste.append(i)
        for i in range(n):
            dpe[nxe[i]] += dpo[i]
            dpo[nxo[i]] += dpe[i]
        return dpo[n - 1] + dpe[n - 1]