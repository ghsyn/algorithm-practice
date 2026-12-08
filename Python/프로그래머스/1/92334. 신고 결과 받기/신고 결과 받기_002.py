from collections import defaultdict

def solution(id_list, report, k):
    pairs = [r.split() for r in set(report)]
    
    take = defaultdict(int)
    for _, t in pairs:
        take[t] += 1
        
    mail = defaultdict(int)
    for g, t in pairs:
        if take[t] >= k:
            mail[g] += 1
    
    return [mail[i] for i in id_list]