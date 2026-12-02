# 실습 2. 사칙연산 계산기 만들기
# match ~ case 문 사용

# 1단계. 숫자 2개 입력받기
num1 = float(input("첫 번째 숫자: "))
num2 = float(input("두 번째 숫자: "))

# 2단계. 연산자 입력받기
operator = input("연산자 (+, -, *, /): ")

# 3단계. match ~ case 문으로 계산하기
match operator:
    case "+":
        print("계산 결과:", num1 + num2)

    case "-":
        print("계산 결과:", num1 - num2)

    case "*":
        print("계산 결과:", num1 * num2)

    case "/":
        if num2 == 0:
            print("오류: 0으로 나눌 수 없습니다.")
        else:
            print("계산 결과:", num1 / num2)

    case _:
        print("오류: 지원하지 않는 연산자입니다.")