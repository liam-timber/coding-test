def solution(code):
    mode = 0
    ret = []

    for idx, ch in enumerate(code):
        if ch == "1":
            mode = 1 - mode  # 0 <-> 1 전환
        elif idx % 2 == mode:  # mode가 0이면 짝수(0), mode가 1이면 홀수(1)
            ret.append(ch)

    return "".join(ret) if ret else "EMPTY"