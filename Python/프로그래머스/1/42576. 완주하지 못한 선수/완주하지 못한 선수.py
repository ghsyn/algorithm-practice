from collections import Counter

def solution(participant, completion):
    p = Counter(participant)
    for c in completion:
        p[c] -= 1
    for k, v in p.items():
        if v != 0:
            return k