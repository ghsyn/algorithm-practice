from collections import defaultdict
import math

def time_cal(in_time, out_time):
    inH, inM = map(int, in_time.split(":"))
    outH, outM = map(int, out_time.split(":"))
    
    h = outH - inH
    m = 0
    if (outM - inM) < 0:
        m = outM + 60 - inM
        h -= 1
    else:
        m = outM - inM
        
    return h * 60 + m

def solution(fees, records):
    total_time = defaultdict(int)
    now = {}
    
    for r in records:
        t, n, c = r.split()
        if c == "IN":
            now[n] = t
        elif c == "OUT":
            pass_time = time_cal(now[n], t)
            total_time[n] += pass_time
            now.pop(n, None)
            
    if now:
        for n, t in now.items():
            pass_time = time_cal(now[n], "23:59")
            total_time[n] += pass_time
    
    answer = []
    for car in sorted(total_time):
        m = total_time[car]
        if m <= fees[0]:
            p = fees[1]
        else:
            p = fees[1] + math.ceil((m - fees[0]) / fees[2]) * fees[3]
        answer.append(p)
        
    return answer