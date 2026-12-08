def solution(answers):
    p = [
        [1, 2, 3, 4, 5],
        [2, 1, 2, 3, 2, 4, 2, 5],
        [3, 3, 1, 1, 2, 2, 4, 4, 5, 5]
    ]
    scores = [0] * len(p)
    
    for idx, ans in enumerate(answers):
        for i in range(3):
            if p[i][idx % len(p[i])] == ans:
                scores[i] += 1
                
    best = max(scores)
    
    return [p + 1 for p, s in enumerate(scores) if s == best]