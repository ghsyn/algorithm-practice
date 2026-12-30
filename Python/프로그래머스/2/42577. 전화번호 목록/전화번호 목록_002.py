def solution(phone_book):
    pb = set(phone_book)

    for pn in pb:
        pn.replace(" ", "")
        for i in range(len(pn) - 1):
            if pn[0:i + 1] in pb:
                return False
    return True