import cv2
import time
from ultralytics import YOLO

model = YOLO("best.onnx", task="detect")
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ Kamera açılamadı!")
    exit()

print("✅ Kamera açıldı | q ile çık")

prev_time = 0
frame_count = 0 # Kare atlamak için sayaç

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame_count += 1

    # Sadece her 3 karede 1 model tespiti yap (İsteğe göre 2 yapabilirsin)
    if frame_count % 3 == 0:
        # imgsz=320 kısmını siliyoruz, standart haline dönüyor
        results = model(frame, conf=0.5)
        annotated_frame = results[0].plot()
    else:
        # Eğer tespit yapılmayan bir kareyse, sadece eski çizimleri gösterir 
        # (veya boş kareyi gösterir, senaryona göre değişir)
        pass 

    # FPS Hesaplama
    current_time = time.time()
    fps = 1 / (current_time - prev_time) if prev_time != 0 else 0
    prev_time = current_time

    # İşlenmiş kare ekranda görünmesi için (frame_count kontrolü dışına alıyoruz)
    try:
        cv2.putText(annotated_frame, f"FPS: {int(fps)}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.imshow("Direnc Tespiti", annotated_frame)
    except NameError:
        # İlk 1-2 kare gelene kadar hata vermemesi için
        cv2.imshow("Direnc Tespiti", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
