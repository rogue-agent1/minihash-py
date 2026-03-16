#!/usr/bin/env python3
"""MinHash for estimating Jaccard similarity between sets."""
import hashlib, sys, struct

class MinHash:
    def __init__(self, num_perm=128):
        self.n = num_perm
        self.hashvalues = [float('inf')] * num_perm
        self._a = [i * 0x517cc1b727220a95 + 0x6c62272e07bb0142 for i in range(num_perm)]
    def update(self, item):
        h = int(hashlib.sha256(item.encode()).hexdigest(), 16) & 0xFFFFFFFF
        for i in range(self.n):
            v = ((h * (i + 1) + self._a[i]) & 0xFFFFFFFF)
            if v < self.hashvalues[i]: self.hashvalues[i] = v
    @staticmethod
    def jaccard(mh1, mh2):
        return sum(a == b for a, b in zip(mh1.hashvalues, mh2.hashvalues)) / len(mh1.hashvalues)

if __name__ == "__main__":
    s1 = set("the quick brown fox jumps".split())
    s2 = set("the quick brown dog leaps".split())
    mh1, mh2 = MinHash(), MinHash()
    for w in s1: mh1.update(w)
    for w in s2: mh2.update(w)
    est = MinHash.jaccard(mh1, mh2)
    actual = len(s1 & s2) / len(s1 | s2)
    print(f"Estimated Jaccard: {est:.3f}\nActual Jaccard:    {actual:.3f}")
