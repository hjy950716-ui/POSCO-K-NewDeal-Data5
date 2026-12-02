name = '홍길동'
status = "정상"
code = 'EQP-001'
print(name, status, code)

sentence = "It's normal"
sentence2 = '이 장비는 "정상" 입니다.'
print(sentence)
print(sentence2)

sentence3 = "'장비1'은 \"정상\"이고, '장비2'는 \"비정상\"입니다."
sentence4 = '\'장비1\'은 "정상"이고, \'장비2\'는 "비정상"입니다.'
print(sentence3)
print(sentence4)

# test="여러로
# 작성하면
# 에러가 나는군요!"

삼중_따옴표 = '''여러줄로
작성했을 때
에러가 나지 않습니다!!'''
print(삼중_따옴표)

##### 이스케이프 문자 \n \t \\
guide = "설비점검 하는 방법 \n1. 전원 켜기 \n2. 센서 확인"
print(guide)

print("이름\t상태")
print("설비1\t정상")

print("C:\\Users\\user\\Desktop\\설비 고장 예측 5기")
print("\\") #\

print('2025', '01', '15', sep='_')

## 실습1. 여러 줄 문자열 만들기
# 1. 삼중 따옴표 사용
print("""가동 점검표
1. 온도 확인
2. 압력 확인""")

print("--------------------")

# 2. 이스케이프 문자 사용
print("가동 점검표\n1. 온도 확인\n2. 압력 확인")

## 실습 2. 설비 라벨 이어 붙이기
# 1단계. 설비 코드 저장
code = "PUMP_A"

# 2단계. 설비 상태 저장
status = "정상"

# 3단계. 날짜 저장
date = "2025-01-15"

# 4단계. + 연산자로 문자열 이어 붙이기
label = code + " / " + status + " / " + date

# 5단계. 결과 출력
print(label)
print(code, status, date, sep=" / ")
print("처리중", end='...')
