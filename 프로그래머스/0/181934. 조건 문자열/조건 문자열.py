def solution(ineq, eq, n, m):
    conditions = {
        (">", "="): n >= m,
        ("<", "="): n <= m,
        (">", "!"): n > m,
        ("<", "!"): n < m,
    }
    return int(conditions[(ineq, eq)])