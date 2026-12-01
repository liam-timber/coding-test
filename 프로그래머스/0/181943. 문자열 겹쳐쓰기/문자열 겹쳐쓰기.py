def solution(my_string, overwrite_string, s):
	str1 = my_string[:s]
	total_len = len(overwrite_string) + s
	str2 = my_string[total_len:]
	answer = str1+overwrite_string+str2
	return answer