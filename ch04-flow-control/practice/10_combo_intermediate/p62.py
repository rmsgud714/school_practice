"""
글로벌시스템융합과 프로그래밍(1) 실습 문제
실습 62: 두 수의 곱 최대

첫 줄에 정수 N(2 이상), 둘째 줄에 N개의 정수(공백 구분)를 입력받아
서로 다른 위치의 두 수의 곱이 최대인 값을 출력하세요.
(리스트/딕셔너리/함수 사용 금지)

힌트:
- 이중 for문으로 모든 쌍을 비교합니다.
- split() 결과를 이중 for로 순회하며 인덱스를 카운트합니다.
"""

n = int(input("N을 입력하세요: "))
nums = input("정수들을 입력하세요: ")
# 아래에 코드를 작성하세요

# 무한 음수
max_num = float('-inf')

# 첫 번째 숫자 선택
for index, num in enumerate(nums.split()):
    num = int(num)

    # 두 번째 숫자 선택
    for index2, num2 in enumerate(nums.split()):
        num2 = int(num2)

        # 숫자가 다른 경우
        if index != index2:
            cal = num * num2
            
            # 최댓값보다 큰 경우
            if cal > max_num:
                max_num = cal

# 출력
print(max_num)

"""
[실행 결과 예시]
N을 입력하세요: 4
정수들을 입력하세요: 3 -5 2 7
21
"""
