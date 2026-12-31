def solution(wallet, bill):
    answer = 0
    
    # 지폐가 지갑보다 작아야 한다
    # 지폐가 지갑보다 작아질 때 까지 반복 접기
    while min(bill) > min(wallet) or max(bill) > max(wallet):
        # 지폐를 접을 떄는 항상 긴 쪽을 반으로 접는다
        # 나머지는 버린다.
        if bill[0] > bill[1]:
            bill[0] //= 2
        else:
            bill[1] //= 2
        answer += 1
    
    return answer