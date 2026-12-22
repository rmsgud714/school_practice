"""
글로벌시스템융합과 프로그래밍(1) 실습 문제
실습 59: 소수 간격 찾기

양의 정수 N(N >= 6)을 입력받아, 2 이상 N 이하의 소수들 사이에서
가장 큰 간격(차이)을 가진 연속한 소수 쌍을 출력하세요.

출력 형식:
소수 목록: 2 3 5 7 ...
최대 간격: A과 B 사이 (간격: C)

간격이 같은 쌍이 여러 개이면 첫 번째(가장 작은) 쌍을 출력합니다.

힌트:
- 먼저 소수를 판별하며 소수 목록 문자열을 구성합니다.
- 이전 소수를 변수에 저장하고, 현재 소수와의 간격을 비교합니다.
"""

n = int(input("N을 입력하세요: "))
# 아래에 코드를 작성하세요

num_list = []
before = 0
max_num = 0

# 소수 찾기
for num in range(2, n + 1):
    # 플레그 선언
    prime = True

    # False가 되는 즉시 break
    for i in range(2, num):
        if num % i == 0:
            prime = False
            break
        
    # 소수인 경우 추가
    if prime:
        num_list.append(num)

        # 이전 소수가 없으면 계산X
        if before != 0:
            
            # 간격 구하기
            gap = num - before

            # 최대 간격인 경우 저장
            if gap > max_num:
                max_num = gap
                a = before
                b = num
        # 숫자 동기화
        before = num

# 출력
print("소수 목록:", *num_list)
print(f"최대 간격: {a}과 {b} 사이 (간격: {max_num})")

"""
[실행 결과 예시]
N을 입력하세요: 30
소수 목록: 2 3 5 7 11 13 17 19 23 29
최대 간격: 23과 29 사이 (간격: 6)
"""
