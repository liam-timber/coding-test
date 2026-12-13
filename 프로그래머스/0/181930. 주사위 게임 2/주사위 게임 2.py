def solution(a, b, c):
    unique_count = len({a, b, c})
    
    s1 = a + b + c
    s2 = a**2 + b**2 + c**2
    s3 = a**3 + b**3 + c**3
    
    if unique_count == 3:
        return s1
    elif unique_count == 2:
        return s1 * s2
    else:
        return s1 * s2 * s3