### 문자열 함수 실습
# 1번. ' [WARNing] ' → 'WARNING'
log = " [WARNing] "
print("1번:", log.strip().strip("[]").upper())
# 결과: 1번: WARNING

# 2번. 'temp,pressure,vibration' → 'VIBRATION / PRESSURE / TEMP'
sensors = "temp,pressure,vibration"
print("2번:", " / ".join(sensors.upper().split(",")[::-1]))
# 결과: 2번: VIBRATION / PRESSURE / TEMP

# 3번. ' EQP-01 , NORMAL , 85.5 ' → 'normal'
data = " EQP-01 , NORMAL , 85.5 "
print("3번:", data.split(",")[1].strip().lower())
# 결과: 3번: normal

# 4번. ' ###[ PUMP-07 ]### ' → 'pump_07'
text = " ###[ PUMP-07 ]### "
print("4번:", text.strip().strip("#[]").strip().lower().replace("-", "_"))
# 결과: 4번: pump_07

# 5번. ' TEMP / Pressure | vibration ' → 'temp,pressure,vibration'
data = " TEMP / Pressure | vibration "
print("5번:", data.strip().lower().replace(" / ", ",").replace(" | ", ","))
# 결과: 5번: temp,pressure,vibration