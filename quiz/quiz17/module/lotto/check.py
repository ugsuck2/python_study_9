

def check(my, win):
    count = len(set(my) & set(win))   

    if count == 6:
        rank = '1등'
    elif count == 5:
        rank = '2등'
    elif count == 4:
        rank = '3등'
    elif count == 3:
        rank = '4등'
    else:
        rank = '꽝'

    return count, rank