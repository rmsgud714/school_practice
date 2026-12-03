"""
글로벌시스템융합과 프로그래밍(1) 실습 문제
실습 43: 가위바위보 5판 3선승

컴퓨터의 패턴이 고정되어 있습니다 (5판: 가위, 바위, 보, 가위, 바위).
사용자가 매 라운드 가위(1)/바위(2)/보(3)를 입력합니다.
먼저 3승하면 게임이 종료됩니다. 5판이 끝나도 종료됩니다.

힌트:
- 컴퓨터의 각 라운드 선택을 변수로 미리 저장합니다.
- 라운드 번호에 따라 if/elif로 컴퓨터 선택을 결정합니다.
- 승/패 판정: (사용자 - 컴퓨터) 값을 이용하면 편합니다.
"""

# 컴퓨터 패턴 (1:가위, 2:바위, 3:보)
com_r1 = 1  # 1라운드: 가위
com_r2 = 2  # 2라운드: 바위
com_r3 = 3  # 3라운드: 보
com_r4 = 1  # 4라운드: 가위
com_r5 = 2  # 5라운드: 바위

player_wins = 0
com_wins = 0
round_num = 1

# 아래에 가위바위보 5판 3선승 코드를 작성하세요

# 5번 시작
while round_num <= 5:

    print(f"\n[라운드 {round_num}]")
    player = int(input("가위(1)/바위(2)/보(3) 입력: "))

    # 라운드에 맞는 컴퓨터 숫자 정하기
    if round_num == 1:
        computer = com_r1
    elif round_num == 2:
        computer = com_r2
    elif round_num == 3:
        computer = com_r3
    elif round_num == 4:
        computer = com_r4
    else:
        computer = com_r5

    # 숫자를 가위바위보 글자로 바꾸기
    if player == 1:
        player_name = "가위"
    elif player == 2:
        player_name = "바위"
    else:
        player_name = "보"

    if computer == 1:
        computer_name = "가위"
    elif computer == 2:
        computer_name = "바위"
    else:
        computer_name = "보"

    # 승리, 패배, 무승부 확인
    if player == computer:
        print(f"나: {player_name} vs 컴퓨터: {computer_name} → 무승부")

    elif (player - computer) == 1 or (player - computer) == -2:
        player_wins += 1
        print(f"나: {player_name} vs 컴퓨터: {computer_name} → 승리!")

    else:
        com_wins += 1
        print(f"나: {player_name} vs 컴퓨터: {computer_name} → 패배!")

    # 현재 점수 출력
    print(f"(현재 스코어) 나 {player_wins} : {com_wins} 컴퓨터")

    # 3승을 먼저 했는지 확인
    if player_wins == 3 or com_wins == 3:
        break

    # 다음 라운드로 이동
    round_num += 1

# 최종 결과 출력
if player_wins > com_wins:
    print(f"\n나의 승리! ({player_wins}:{com_wins})")
elif com_wins > player_wins:
    print(f"\n컴퓨터의 승리! ({player_wins}:{com_wins})")
else:
    print(f"\n무승부! ({player_wins}:{com_wins})")

"""
[실행 결과 예시]
=== 가위바위보 5판 3선승 ===

[라운드 1]
가위(1)/바위(2)/보(3) 입력: 2
나: 바위 vs 컴퓨터: 가위 → 승리!
(현재 스코어) 나 1 : 0 컴퓨터

[라운드 2]
가위(1)/바위(2)/보(3) 입력: 3
나: 보 vs 컴퓨터: 바위 → 승리!
(현재 스코어) 나 2 : 0 컴퓨터

[라운드 3]
가위(1)/바위(2)/보(3) 입력: 3
나: 보 vs 컴퓨터: 보 → 무승부
(현재 스코어) 나 2 : 0 컴퓨터

[라운드 4]
가위(1)/바위(2)/보(3) 입력: 2
나: 바위 vs 컴퓨터: 가위 → 승리!
(현재 스코어) 나 3 : 0 컴퓨터

나의 승리! (3:0)
"""
