import serial
import time
ser = serial.Serial('COM4', 115200, timeout=1)
time.sleep(2)
ser.write(b'1')
print('STM32:', ser.readline().decode().strip())
time.sleep(2)
ser.write(b'0')
print('STM32:', ser.readline().decode().strip())
ser.close()
