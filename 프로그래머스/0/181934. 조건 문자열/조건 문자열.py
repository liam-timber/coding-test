
def solution(ineq, eq, n, m):
	comp = ineq + eq
	if comp == ">=" :
		result = n >= m
	elif comp == "<=":
		result = n <= m
	elif comp == ">!":
		result = n > m
	else :
		result = n < m
	return int(result)