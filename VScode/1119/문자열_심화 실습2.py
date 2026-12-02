#### 문자열_심화 실습2
# 1번. 주어진 데이터 저장
log = " 2026/11/19 23:58:45 | DELAY=135s | EQP-09 "

# 2번. 구분자에 맞춰 분리
data = log.strip().split("|")

# 3번. 날짜, 시작 시각, 소요시간, 설비 코드 추출
date_time = data[0].strip().split()
date = date_time[0]
start_time = date_time[1]
delay = int(data[1].strip().replace("DELAY=", "").replace("s", ""))
eqp = data[2].strip()

# 4번. 시작 시각을 시, 분, 초로 나누어 정수 변환
time = start_time.split(":")
hour = int(time[0])
minute = int(time[1])
second = int(time[2])

# 5번. 시작 시각을 초 단위로 환산
start_seconds = hour * 3600 + minute * 60 + second

# 6번. 소요시간을 더해 완료 시각 계산
finish_seconds = start_seconds + delay

# 7번. 날짜 변경 여부 확인
date_change = finish_seconds >= 86400

# 8번. 완료 시각을 시, 분, 초로 재계산
finish_seconds = finish_seconds % 86400
finish_hour = finish_seconds // 3600
finish_minute = (finish_seconds % 3600) // 60
finish_second = finish_seconds % 60

# 9번. 예상 결과 출력
print("===== 설비 작업 정보 =====")
print(f"설비 코드: {eqp}")
print(f"작업 날짜: {date}")
print(f"작업 시작 시각: {hour}시 {minute}분 {second}초")
print(f"소요시간: {delay}초")
print()
print(f"완료 시각: {finish_hour}시 {finish_minute}분 {finish_second}초")
print(f"날짜 변경 여부: {date_change}")