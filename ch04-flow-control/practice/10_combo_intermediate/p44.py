"""
글로벌시스템융합과 프로그래밍(1) 실습 문제
실습 44: 암호 해독 (시저 암호)

시저 암호는 각 글자를 알파벳에서 N만큼 이동시키는 암호 방식입니다.
예: N=3이면 A→D, B→E, Z→C (순환)

사용자가 모드(1:인코딩, 2:디코딩)와 이동 칸수(N)를 선택하고
문장을 입력하면 변환된 결과를 출력합니다.

힌트:
- ord()로 문자의 아스키 코드를 얻고, chr()로 다시 문자로 변환합니다.
- 소문자 a~z: ord('a')=97, ord('z')=122
- 대문자 A~Z: ord('A')=65, ord('Z')=90
- 알파벳이 아닌 문자는 그대로 유지합니다.
- 순환 처리에 % 26을 활용합니다.
"""

mode = int(input("모드 선택 (1:인코딩, 2:디코딩): "))
shift = int(input("이동 칸수(N)를 입력하세요: "))
text = input("문장을 입력하세요: ")

result = ""

# 아래에 시저 암호 인코딩/디코딩 코드를 작성하세요

# 2이면 이동 방향 반대로 변경
if mode == 2:
    # 부호를 반대로 변경
    shift = -shift

# 문장의 글자 하나씩 확인
for char in text:

    # 소문자인 경우
    if 'a' <= char <= 'z':
        num = ord(char) - ord('a')
        # 숫자 더하기 위해 % 26
        num = (num + shift) % 26
        result += chr(num + ord('a'))

    # 대문자인 경우
    elif 'A' <= char <= 'Z':
        num = ord(char) - ord('A')
        # 숫자 더하기 위해 % 26
        num = (num + shift) % 26
        result += chr(num + ord('A'))

    # 알파벳이 아닌 경우
    else:
        result += char
# 출력
print("결과:", result)


"""
[실행 결과 예시]
--- 인코딩 ---
모드 선택 (1:인코딩, 2:디코딩): 1
이동 칸수(N)를 입력하세요: 3
문장을 입력하세요: Hello World!
결과: Khoor Zruog!

--- 디코딩 ---
모드 선택 (1:인코딩, 2:디코딩): 2
이동 칸수(N)를 입력하세요: 3
문장을 입력하세요: Khoor Zruog!
결과: Hello World!
"""
