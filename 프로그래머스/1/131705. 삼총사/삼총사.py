def solution(number):
    answer = 0
    
    n = len(number)
    
    # 리스트의 서로 다른 3개 원소의 합이 0인 경우의 수 구하기
    for i in range(n):
        ni = number[i]
        for j in range(i+1, n):
            nj = number[j]
            for k in range(j+1, n):
                nk = number[k]
                if (ni + nj + nk) == 0:
                    answer += 1
    
    return answer