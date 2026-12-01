"""
글로벌시스템융합과 프로그래밍(1) 실습 문제
실습 41: 숫자 야구

3자리 정답(중복 없음)이 고정되어 있습니다.
사용자가 3자리 숫자를 입력하면 스트라이크/볼을 판정합니다.
정답을 맞출 때까지(3스트라이크) 반복합니다.

규칙:
- 스트라이크: 같은 숫자가 같은 자리에 있을 때
- 볼: 같은 숫자가 다른 자리에 있을 때
- 아웃: 같은 숫자가 하나도 없을 때

힌트:
- 정답과 입력을 각 자릿수별로 비교합니다.
- while 루프로 맞출 때까지 반복합니다.
- 자릿수 비교에 // 와 % 연산을 활용합니다.
"""

# 정답 (3자리, 중복 없는 숫자)
answer_d1 = 3  # 백의 자리
answer_d2 = 1  # 십의 자리
answer_d3 = 7  # 일의 자리

attempt = 0  # 시도 횟수

# 아래에 숫자 야구 게임 코드를 작성하세요


# 정답을 맞출 때까지 반복
while True:
    num = int(input("3자리 숫자를 입력하세요: "))
    attempt += 1

    # 입력한 숫자를 각각 자리별로 분리
    input_1 = num // 100
    input_2 = num // 10 % 10
    input_3 = num % 10

    strike = 0
    ball = 0

    # 스트라이크 판정
    if input_1 == answer_d1:
        strike += 1
    if input_2 == answer_d2:
        strike += 1
    if input_3 == answer_d3:
        strike += 1

    # 볼 판정
    if input_1 == answer_d2 or input_1 == answer_d3:
        ball += 1
    if input_2 == answer_d1 or input_2 == answer_d3:
        ball += 1
    if input_3 == answer_d1 or input_3 == answer_d2:
        ball += 1

    # 정답 확인
    if strike == 3:
        print("3스트라이크! 정답입니다!")
        print(f"총 {attempt}번 만에 맞추셨습니다!")
        break

    # 결과 출력
    elif strike == 0 and ball == 0:
        print("아웃")

    else:
        print(f"{strike}스트라이크 {ball}볼")

"""
[실행 결과 예시]
3자리 숫자를 입력하세요: 123
1스트라이크 1볼
3자리 숫자를 입력하세요: 315
2스트라이크 0볼
3자리 숫자를 입력하세요: 317
3스트라이크! 정답입니다!
총 3번 만에 맞추셨습니다!
"""
