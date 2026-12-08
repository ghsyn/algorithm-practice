def solution(record):
    inout = []
    change = {}
    
    for r in record:
        parts = r.split()
        c, u = parts[0], parts[1]
        if c == "Enter":
            inout.append([u, "들어왔습니다."])
            change[u] = parts[2]
        elif c == "Leave":
            inout.append([u, "나갔습니다."])
        elif c == "Change":
            change[u] = parts[2]
    
    return [change[u] + "님이 " + msg for u, msg in inout]