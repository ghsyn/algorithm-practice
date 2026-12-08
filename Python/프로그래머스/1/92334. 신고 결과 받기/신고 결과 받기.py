from collections import defaultdict

def solution(id_list, report, k):
    report = set(report)
    
    take = defaultdict(int)
    for r in report:
        g, t = r.split()
        take[t] += 1
        
    mail = defaultdict(int)
    for r in report:
        g, t = r.split()
        if take[t] >= k:
            mail[g] += 1
    
    answer = [mail[i] for i in id_list]
    return answer