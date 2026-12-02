# replace -> 문자열 바꾸기, 지우기
print(" 정 상 가 동".replace(" ", "-"))
print(" 정 상 가 동".replace(" ", "")) # 공백 제거
print("falut".replace("falut", "고장")) # 고장

# "3,000" -> 숫자 3000
print(int("3,000".replace(",", ""))) # int형 3000
# 010-1234 5678 -> 01012345678
print("010-1234 5678".replace("-","").replace(" ","")) # 01012345678

# 문자열.split(생략가능구분자)
list=[10, 20, 30, "hello", False]
print(list[3]) # hello
print(list[1]) # 20

coffee = "에스프레소 카페라떼 아메리카노"
print(coffee.split()) # ['에스프레소', '카페라떼', '아메리카노']
coffee_list = coffee.split()
print(coffee_list[2])

print("사과,배,감".split(","))
print("사과,배,감".split(",")[2]) # 감

# 실습
date = '2025-01-15'
day = date.split("-")[2]
print(day) # 15

print(coffee.split(" ", 1))

###실습 
# 1번. '설비 정상 가동' 저장 후 '정상'을 '점검'으로 바꿔 출력
text1 = '설비 정상 가동'
print("1번:", text1.replace("정상", "점검"))

# 2번. 'PUMP A 03' 저장 후 공백 기준으로 분리하여 리스트 출력
text2 = 'PUMP A 03'
print("2번:", text2.split())

# 3번. 'a,b,c,d' 저장 후 ','을 기준으로 분리
text3 = 'a,b,c,d'
print("3번:", text3.split(","))

# 4번. 'a,b,c,d' 저장 후 첫 번째 ','을 기준으로 한 번만 나누기
text4 = 'a,b,c,d'
print("4번:", text4.split(",", 1))

#구분자가될문자열.join([리스트])
list1=['2026', '11', '19']
# 2026-11-19, 2026.11.19
print('-'.join(list1))
print('.'.join(list1))

### 실습2
# 1번. ['2025', '01', '15'] 준비 후 '-'으로 연결하기
date1 = ['2025', '01', '15']
print("1번:", "-".join(date1))
# 결과: 1번: 2025-01-15

# 2번. 2025, 1, 15를 '-'와 ','로 각각 연결하기
date2 = ['2025', '1', '15']
print("2번:", "-".join(date2))
print("2번:", ",".join(date2))
# 결과: 2번: 2025-1-15
# 결과: 2번: 2025,1,15

# 3번. '2025/01/15'를 '/' 기준으로 나눈 후 '-'으로 합치기
date3 = '2025/01/15'
print("3번:", "-".join(date3.split("/")))
# 결과: 3번: 2025-01-15

# 4번. '1, NORMAL ,25.3' 저장 후 ',' 기준으로 나누고
# 1번 인덱스를 공백 제거 및 소문자로 변환하여 출력

prac4 = '1, NORMAL ,25.3'
prac4 = prac4.split(',')
print(prac4)
# 결과: ['1', ' NORMAL ', '25.3']

print(prac4[1].strip().lower())
# 결과: normal


### 실습3
# 1번. 앞뒤 공백 제거 후 소문자로 변환
text = "   PyThOn   "
print("1번:", text.strip().lower())
# 결과: 1번: python

# 2번. 공백과 '-' 제거
phone = "  010 - 1234 - 5678  "
print("2번:", phone.replace(" ", "").replace("-", ""))
# 결과: 2번: 01012345678

# 3번. 공백 제거 후 각 단어의 첫 글자를 대문자로 변환
name = "   kIM    cHUL   sOO   "
print("3번:", " ".join(name.split()).title())
# 결과: 3번: Kim Chul Soo

# 4번. 공백 제거 후 소문자로 변환하고 공백을 '_'로 변경
filename = "  Sensor Data 2026.CSV  "
print("4번:", filename.strip().lower().replace(" ", "_"))
# 결과: 4번: sensor_data_2026.csv

# 5번. '----'를 '-'로 변경
data = "TEMP----PRESSURE----STATUS"
print("5번:", data.replace("----", "-"))
# 결과: 5번: TEMP-PRESSURE-STATUS