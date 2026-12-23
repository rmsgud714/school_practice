"""
글로벌시스템융합과 프로그래밍(1) 실습 문제
실습 61: 최대 연속 합

첫 줄에 정수 N, 둘째 줄에 N개의 정수(공백 구분)를 입력받아
연속 부분합 중 최대값을 출력하세요.
(리스트/딕셔너리/함수 사용 금지, 변수만 사용)

카데인 알고리즘 변형:
- current_sum에 현재 값을 더하되, 현재 값이 더 크면 현재 값부터 다시 시작
- max_sum은 항상 최대값을 유지

힌트:
- split()으로 나눈 문자열을 for문으로 순회하며 int로 변환합니다.
- current_sum과 max_sum 두 변수로 관리합니다.
"""

n = int(input("N을 입력하세요: "))
nums = input("정수들을 입력하세요: ")
# 아래에 코드를 작성하세요

current_sum = 0
max_sum = -1000000000

# 숫자 대입
for num in nums.split():
    # 숫자형으로 변환
    num = int(num)

    # 지금 숫자가 더 큰 경우
    if current_sum + num < num:
        current_sum = num
    else: # 새로 갱신
        current_sum = current_sum + num
        
  # 최대 합계 갱신
    if current_sum > max_sum:
        max_sum = current_sum
        
# 출력
print(max_sum)

"""
[실행 결과 예시]
N을 입력하세요: 5
정수들을 입력하세요: 2 -3 4 -1 2
5
"""
