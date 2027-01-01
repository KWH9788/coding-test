from math import sqrt

# 소수 판별 함수
def is_prime(num):
    # 2 부터 제곱근까지 나누기
    for i in range(2, int(sqrt(num)+1)):
        if num % i == 0:
            return False    # 나누어 떨어지면 소수가 아님
    return True

def solution(nums):
    answer = 0
    
    # 원소 개수 저장
    n = len(nums)
    
    # 3개의 수를 더한 경우의 원소들 저장
    cases = []
    for i in range(n):
        for j in range(i+1, n):
            for k in range(j+1, n):
                cases += [nums[i]+nums[j]+nums[k]]
    
    # 그 중에 소수인 원소 개수
    for case in cases:
        if is_prime(case):
            answer += 1
            
    return answer