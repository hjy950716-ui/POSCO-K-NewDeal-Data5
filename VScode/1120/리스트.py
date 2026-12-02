numbers = [25, 80, 30, 50, 11, 12]
machines = ["펌프", "모터", "압축기"]
mixed = [True, False, "문자열", 100, [1,2,3]]
print(numbers)
print(machines)
print(mixed)

### len(리스트) : 리스트의 요소 개수 확인
print(f'numbers의 요소 개수 확인 {len(numbers)}')
print(f'mixed의 요소 개수 확인 {len(mixed)}')
print(f'list의 요소 개수 확인 {len(["a", "b", "c"])}')
print(f'비어있는 리스트 요소 개수 확인 {len([])}') # 0

### 리스트의 인덱싱, 슬라이싱
# 슬라이싱: 결과값이 리스트, 원본 리스트를 변경하지 않음
numbers = [25, 80, 30, 50, 11, 12]
mixed = [True, False, "문자열", 100, [1, 2, 3]]
print(numbers[3])
print(mixed[-2])
print(mixed[-1][0])

# 30~11
print(numbers[2:5])
print(numbers[::-1])

### 리스트의 데이터 변경하기 (인덱싱을 통해 값 변경)
# 원본 데이터가 변경
numbers = [25, 27, 30, 32, 34, 36]
numbers[2] = 100
print(numbers) # [25, 27, 100, 32, 34, 36]

### in, not in -> True, False 로 결과 확인 가능
machines = ["펌프", "모터", "압축기"]
print("펌프" in machines) # True
print("펌프 " in machines) # False
print("실린더" not in machines) # True

### 실습 2. 인덱스로 값 꺼내기
# 1단계. 시간대 온도 6개를 리스트로 저장
temps = [22, 25, 27, 26, 24, 23]

# 2단계. 첫 번째 값을 인덱스 0으로 꺼내 출력
print(temps[0])

# 3단계. 세 번째 값을 꺼내 출력
print(temps[2])

# 4단계. 마지막 값을 음수 인덱스로 꺼내 출력
print(temps[-1])

### 실습 3. 인덱스로 값 꺼내서 계산하기
# 1단계. 라인 생산량 6개를 리스트로 저장
production = [100, 200, 300, 400, 500, 600]

# 2단계. 첫 값과 마지막 값을 각각 인덱스로 꺼내 변수에 담기
first = production[0]
last = production[-1]

# 3단계. 두 값을 더한 합을 출력
print(first + last)

# 4단계. 두 값을 더해 2로 나눈 중간값을 출력
print((first + last) / 2)


##### 리스트의 함수 사용해보기 ######
### 리스트.index(요소) '
# -> 리스트 안에 요소가 몇번 인덱스에서 처음 등장하는지
# -> 요소가 없으면 Error
numbers = [25, 27, 30, 32, 34, 36]
# print(numbers.index(100)) # Error
print(numbers.index(34)) # 4

### 리스트.append(값)
# -> 리스트의 맨 뒤에 원하는 값 추가

### 리시트.insert(위치인덱스, 값)
# -> 리스트의 특정 위치인덱스에 원하는 값을 추가

### 리스트1.extend(리스트2)
# 리스트1에 리스트2를 붙여주는 함수
data = [25, 26, 27]
data.append(28)
print(data)

data.insert(0,24)
print(data)

data.extend([29,30,31])
print(data)


### 실습 7. 측정값 추가하기
prac_list = []
prac_list.append(30)
prac_list.insert(0, 28)
print(prac_list)
prac_list.extend([31,32])
print(prac_list) # [28, 30, 31, 32]
prac_list.insert(-1, 50) # [28, 30, 31, 50, 32]
prac_list.insert(100, 100) # [28, 30, 31, 50, 32, 100]
print(prac_list)

# 리스트끼리의 덧셈 연산(리스트 합치기), 리스트* 숫자 연산(반복) 가능
print([1,2,3]+[2,3,4]) # [1, 2, 3, 2, 3, 4]
print([1,2,3]*3) # [1, 2, 3, 1, 2, 3, 1, 2, 3]

### 리스트.remove(값)
### 리스트.pop(인덱스번호)
# -> pop의 반환값이 존재해서 제거되는 값을 따로 저장할 수 있음
### del 리스트[인덱싱 or 슬라이싱]
data = [25, 26, 27, 28, 29, 30]
value1 = data.remove(25)
print(data) # [26, 27, 28, 29, 30]
print(value1) # None

value2 = data.pop(2) # 28
print(data) # [26, 27, 29, 30]
print(value2) # 28

del data[2]
print(data) # [26, 27, 30]
del data[1:]
print(data) # [26]


### 실습 8. 잘못된 값 제거하기
# 1단계. 이상값 999가 있는 리스트 저장
temps = [25, 26, 999, 24, 28, 26]

# 2단계. remove로 이상값을 값 기준으로 제거
temps.remove(999)
print(temps)

# 3단계. pop으로 특정 위치 값을 꺼내며 제거
removed = temps.pop(1)
print("꺼낸 값", removed)

# 4단계. del로 첫 번째 값을 삭제하고 전체 출력
del temps[0]
print(temps)

### 리스트 탐색, 정렬
### 리스트.sort()
# -> 기본적으로 오름차순 정렬,
# -> 괄호 안에 reverse=True 옵션 작성시 내림차순 정렬 가능

### 리스트.reverse() -> 리스트의 순서를 거꾸로 뒤집어 줌. (원본 리스트 변경)

### 리스트.count(값), 리스트.index(값)
data = [27, 24, 30, 22, 26]
data.sort()
print(data) # 내림차순 정렬
data.sort(reverse=True)
print(data) # 오름차순 정렬

data = [27, 24, 30, 22, 26]
data.reverse() # 순서 뒤집기
print(data)

raw_data = ["정상", "이상", "이상", "정상", "이상"]
# "정상"의 개수를 세어보기
print(raw_data.count("정상")) # 2
# "이상"이 처음 등장하는 인덱스를 출력해보기
print(raw_data.index("이상")) # 1

### 실습 9. 정렬하고 탐색하기
# 1단계. 온도 리스트를 저장
temps = [27, 24, 30, 22, 28, 24, 26]

# 2단계. sort로 오름차순 정렬해 출력
temps.sort()
print(temps)

# 3단계. reverse로 뒤집어 출력
temps.reverse()
print(temps)

# 4단계. count로 24의 개수 출력
print(temps.count(24))

# 5단계. index로 24의 처음 위치 출력
print(temps.index(24))
