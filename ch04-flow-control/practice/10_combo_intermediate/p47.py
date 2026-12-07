"""
글로벌시스템융합과 프로그래밍(1) 실습 문제
실습 47: 타자 연습

주어진 문장이 표시되고, 사용자가 같은 문장을 입력합니다.
글자별로 비교하여 정확도를 계산합니다.

힌트:
- 원본 문장과 입력 문장을 한 글자씩 비교합니다.
- 두 문장의 길이가 다를 수 있으므로 짧은 쪽 기준으로 비교합니다.
- 길이 차이도 오류로 처리합니다.
- 정확도 = (맞은 글자 수 / 원본 글자 수) * 100
"""

# 연습 문장 (3문장을 순서대로 진행)
text1 = "Hello Python"
text2 = "I love coding"
text3 = "Practice makes perfect"

total_correct = 0  # 전체 맞은 글자
total_char = 0    # 전체 글자 수
round_num = 1

print("=== 타자 연습 ===")
print("표시된 문장을 정확히 입력하세요!\n")

# 아래에 타자 연습 코드를 작성하세요
# 3개의 문장에 대해 각각 정확도를 구하고 전체 정확도도 출력합니다.

# 문장 대입
for original in [text1, text2, text3]:
    
    print(f"[{round_num}번 문장] {original}")
    # 입력받기
    user_text = input("입력: ")

    correct = 0  # 이번 문장에서 맞은 글자 수

    # 두 문장 중 짧은 길이만큼 비교
    compare_len = min(len(original), len(user_text))

    # 짧은 길이만큼 반복
    for index in range(compare_len):
        if original[index] == user_text[index]:
            correct += 1

    # 원본 길이 기준으로 정확도 계산
    accuracy = correct / len(original) * 100

    print(f"정확도: {accuracy:.1f}% ({correct}/{len(original)} 글자)\n")

    # 전체 결과에 이번 문장 결과 더하기
    total_correct += correct
    total_char += len(original)

    # 다음 반복 += 1
    round_num += 1

# 전체 정확도 계산
total_accuracy = total_correct / total_char * 100

print("=== 최종 결과 ===")
print(f"전체 정확도: {total_accuracy:.1f}% ({total_correct}/{total_char} 글자)")

"""
[실행 결과 예시]
=== 타자 연습 ===
표시된 문장을 정확히 입력하세요!

[1번 문장] Hello Python
입력: Hello Pithon
정확도: 91.7% (11/12 글자)

[2번 문장] I love coding
입력: I love coding
정확도: 100.0% (13/13 글자)

[3번 문장] Practice makes perfect
입력: Practise make perfect
정확도: 90.9% (20/22 글자)

=== 최종 결과 ===
전체 정확도: 93.6% (44/47 글자)
"""
