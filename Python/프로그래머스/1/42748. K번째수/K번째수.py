def solution(array, commands):
    answer = []
    for c in commands:
        i, j, k = c
        str = sorted(array[i - 1:j])
        answer.append(str[k - 1])
    return answer