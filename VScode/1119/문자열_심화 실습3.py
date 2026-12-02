#### 문자열_심화 실습 3
# 1번. 주어진 데이터 저장
line1 = " LOT-A | 1,200 | 36 | 8h "
line2 = "lot_a,850,17,5h"

# 2번. 구분자에 맞춰 분리
line1 = line1.split("|")
line2 = line2.split(",")

# 3번. 생산라인 코드 대문자 통일 및 -를 _로 변경
code1 = line1[0].strip().upper().replace("-", "_")
code2 = line2[0].strip().upper().replace("-", "_")

# 4번. 생산량을 정수형으로 변환
qty1 = int(line1[1].strip().replace(",", ""))
qty2 = int(line2[1].strip().replace(",", ""))

# 5번. 불량품 수를 정수형으로 변환
defect1 = int(line1[2].strip())
defect2 = int(line2[2].strip())

# 6번. 가동시간 h 제거 후 정수형으로 변환
hour1 = int(line1[3].strip().replace("h", ""))
hour2 = int(line2[3].strip().replace("h", ""))

# 7번. 생산라인 코드 일치 여부 확인
same_line = code1 == code2

# 8번. 각 데이터의 불량률 계산
rate1 = (defect1 / qty1) * 100
rate2 = (defect2 / qty2) * 100

# 9번. 2차 불량률이 1차보다 낮은지 확인
improved = rate2 < rate1

# 10번. 전체 생산량 및 불량품 수 계산
total_qty = qty1 + qty2
total_defect = defect1 + defect2

# 11번. 통합 불량률 계산
total_rate = (total_defect / total_qty) * 100

# 12번. 총 가동시간 및 시간당 평균 생산량 계산
total_hour = hour1 + hour2
avg_qty = total_qty / total_hour

# 13번. 동일 라인이고 불량률이 개선되었는지 확인
final_result = same_line and improved

# 14번. 예상 결과 출력
print("===== 생산 데이터 분석 =====")
print(f"생산라인 코드: {code1}")
print(f"라인 코드 일치: {same_line}")
print()
print(f"[1차 생산] 생산량 {qty1}개 / 불량품 {defect1}개")
print(f"불량률: {rate1:.2f}%")
print(f"[2차 생산] 생산량 {qty2}개 / 불량품 {defect2}개")
print(f"불량률: {rate2:.2f}%")
print()
print(f"[통합 분석] 생산량 {total_qty}개 / 불량품 {total_defect}개")
print(f"통합 불량률: {total_rate:.2f}%")
print(f"시간당 평균 생산량: {avg_qty:.2f}개")
print()
print(f"불량률 개선 여부: {improved}")
print(f"최종 판정: {final_result}")