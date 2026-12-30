def solution(phone_book):
    pb = set(phone_book)

    for pn in pb:
        pn = pn.replace(" ", "")
        for i in range(len(pn) - 1):
            a = pn[0:i + 1]
            if a in pb:
                return False
    return True