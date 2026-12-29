from collections import defaultdict

def solution(keymap, targets):
    answer = []
    
    # 알파벳 별 최소 입력 횟수 저장
    w_dict = defaultdict(int)
    for keys in keymap:
        for i, k in enumerate(keys):
            if (w_dict[k] == 0):
                w_dict[k] = i+1
            w_dict[k] = min(w_dict[k], i+1)
    
    # 타겟 문자열 순회
    for target in targets:
        temp = 0
        for t in target:
            if w_dict[t] == 0:
                temp = -1
                break
        
            temp += w_dict[t]
        
        answer += [temp]
        
    return answer