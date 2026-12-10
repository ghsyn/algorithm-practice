from collections import defaultdict

def solution(fees, records):
    base_time, base_fee, unit_time, unit_fee = fees
    now = {}
    total = defaultdict(int)
    
    for r in records:
        t, n, c = r.split()
        h, m = map(int, t.split(":"))
        minute = h * 60 + m
        if c == "IN":
            now[n] = minute
        elif c == "OUT":
            total[n] += minute - now.pop(n)
            
    for n, t in now.items():
        total[n] += (23 * 60 + 59) - t
    
    answer = []
    for n in sorted(total):
        t = total[n]
        p = base_fee
        if t > base_time:
            p += -(-(t - base_time) // unit_time) * unit_fee
        answer.append(p)
    return answer