import cv2
import serial
import time
from datetime import datetime
from tinydb import TinyDB

db = TinyDB('kayitlar.json')
ser = serial.Serial('COM4', 115200, timeout=1)
time.sleep(2)
cap = cv2.VideoCapture(0)
detector = cv2.QRCodeDetector()

while True:
    ret, frame = cap.read()
    if not ret:
        print('Kamera acilamadi!')
        break
    data, _, _ = detector.detectAndDecode(frame)
    if data:
        ser.write(b'1')
        yanit = ser.readline().decode(errors='ignore').strip()
        kayit = {'tarih': datetime.now().strftime('%Y-%m-%d %H:%M:%S'), 'qr': data, 'stm32': yanit}
        db.insert(kayit)
        print('Kaydedildi:', kayit)
        time.sleep(2)
    cv2.imshow('Proje Kamera', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

print('Son kayitlar:', db.all()[-5:])
cap.release()
ser.close()
cv2.destroyAllWindows()
