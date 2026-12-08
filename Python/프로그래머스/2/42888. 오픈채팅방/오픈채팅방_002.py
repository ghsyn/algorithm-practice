def solution(record):
    MSG = {"Enter": "님이 들어왔습니다.", "Leave": "님이 나갔습니다."}
    nickname = {}
    logs = []
    
    for r in record:
        command, uid, *rest = r.split()
        if rest:
            nickname[uid] = rest[0]
        if command in MSG:
            logs.append([uid, command])
    
    return [nickname[u] + MSG[c] for u, c in logs]