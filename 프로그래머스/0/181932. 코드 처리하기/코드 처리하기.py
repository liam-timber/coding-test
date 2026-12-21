def solution(code):
    mode = 0
    ret = ""
    for i in range(len(code)):
        if mode == 0:
            if code[i] != "1" and i % 2 == 0:
                ret += code[i]
            elif code[i] != "1" and i % 2 != 0:
                continue
            else:
                mode = 1
        elif mode == 1:
            if code[i] != "1" and i % 2 == 1:
                ret += code[i]
            elif code[i] != "1" and i % 2 != 1:
                continue
            else:
                mode = 0
    if ret == "":
        return "EMPTY"
    else:
        return ret