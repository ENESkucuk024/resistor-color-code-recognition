# Gerçek Zamanlı Direnç ve Renk Kodu Tespit Sistemi

Bu proje, NVIDIA Jetson Nano üzerinde çalışan gerçek zamanlı bir direnç ve renk kodu tespit sisteminin temel görüntü işleme omurgasını oluşturmaktadır. Sistem, OpenCV kütüphanesi ile kameradan canlı video akışı alırken, önceden eğitilmiş bir YOLO modelini (`best.onnx`) kullanarak ekrandaki dirençleri tespit eder.

## Öne Çıkan Özellikler ve Optimizasyon
- **Gerçek Zamanlı Video Akışı ve Tespit:** OpenCV üzerinden alınan canlı kamera görüntüsünde `best.onnx` modeli ile direnç ve renk kodu tespiti yapılır.
- **Kare Atlama (Frame Skipping) Optimizasyonu:** Jetson Nano gibi gömülü donanımlarda FPS ve akıcılığı korumak için model çıkarımı her karede değil, üç karede bir (`frame_count % 3 == 0`) çalıştırılarak işlemci/GPU yükü hafifletilir.
- **Canlı Görselleştirme ve FPS Takibi:** Tespit kutuları/sonuçları kareler üzerine çizdirilir ve anlık FPS değeri ile birlikte ekrana yansıtılır.

## Demo Videosu
Projenin çalışma videosunu izlemek için: [Demo Videosunu Görüntüle (Google Drive)](https://drive.google.com/file/d/1GwZakpxOMVycxcZzTAQoMlAZ_NDgzoyp/view?usp=drive_link)

## Repo İçeriği
- `best.onnx`: Eğitilmiş YOLO modeli (ONNX formatında)
- `kameratest.py` (veya ana betik dosyası): Kamera akışı, kare atlama mantığı, model çıkarımı ve görselleştirme kodu
- `requirements.txt`: Gerekli Python kütüphaneleri

