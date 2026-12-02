# 실습 3. ATM 출금 가능 여부 판정

# 1단계. 현재 잔액과 출금 금액 입력받기
balance = int(input("현재 잔액: "))
money = int(input("출금 금액: "))

# 2단계. 출금 조건 확인
if money < 1000 or money > 100000:
    print("출금 실패: 출금 금액은 1,000원~100,000원이어야 합니다.")

elif money % 1000 != 0:
    print("출금 실패: 1,000원 단위로만 출금 가능합니다.")

elif money > balance:
    print("출금 실패: 잔액이 부족합니다.")

# 3단계. 모든 조건을 만족하면 출금 성공
else:
    balance = balance - money
    print("출금 성공!")
    print(f"남은 잔액: {balance}원")