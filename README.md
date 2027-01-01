# 🖼️ Gar Live Wallpaper

Ứng dụng hình nền động siêu nhẹ, tối ưu tài nguyên dành cho **Windows 10 / Windows 11/ Linux / MacOS 12 (Monterey) trở lên  **

 ## 📸 Giao diện & Hiệu năng thực tế

<p align="center">
  <img width="800" alt="Giao diện Gar Live Wallpaper" src="https://github.com/user-attachments/assets/f71131e9-0a85-44ee-b974-c5df789f8378" />
</p>

<p align="center">
  <b>Mức tiêu thụ tài nguyên thực tế trên Task Manager (0% CPU • 1,5% RAM • 0% GPU • Rất thấp):</b><br><br>
  <img width="561" alt="Thông số Task Manager Gar Live Wallpaper" src="https://github.com/user-attachments/assets/55b411cb-edc6-4d67-a32e-6abef3b81b08" />
</p>

## ✨ Tính năng nổi bật
* **Siêu tiết kiệm tài nguyên:** Tiêu thụ gần như **0% CPU/GPU** khi chạy nền, ít tốn RAM.
* **Tự động tạm dừng thông minh:** Tự động dừng hiệu ứng khi bạn mở game hoặc ứng dụng toàn màn hình để không gây giật lag.
* **10 hiệu ứng hình nền động tích hợp sẵn:**
  * Bay trong vũ trụ (`Space`)
  * Mưa Matrix (`Matrix`)
  * Sóng biển (`Waves`)
  * Cực quang (`Aurora`)
  * Tuyết rơi (`Snow`)
  * Mưa đêm (`Rain`)
  * Đom đóm (`Firefly`)
  * Synthwave (`Synthwave`)
  * Mạng lưới hạt (`Network`)
  * Đồng hồ thời gian thực (`Clock`)
* **Hỗ trợ đa dạng nguồn hình nền:** Thêm trực tiếp file **Video (`.mp4`, `.webm`)**, **Ảnh động (`.gif`)**, **Ảnh tĩnh**, **HTML** hoặc **Link trang web**.
* **Tùy chỉnh linh hoạt:** Chỉnh tốc độ chuyển động và giới hạn **FPS (15 / 30 / 60)** theo cấu hình máy.
* **Chạy ngầm gọn nhẹ (System Tray):** Bấm nút `X` để ẩn cửa sổ xuống khay hệ thống ở góc phải thanh Taskbar mà hình nền vẫn chạy mượt mà.

## 📥 Tải về và sử dụng
1. Truy cập mục [**Releases**](https://github.com) ở cột bên phải.
2. Tải về file **`gar live wallpaper.exe`** trong phiên bản mới nhất.
3. Mở file `.exe` để chạy trực tiếp (không cần cài đặt thêm môi trường).
4. Bấm nút **`X`** để thu nhỏ xuống khay hệ thống; chuột phải vào biểu tượng ở khay hệ thống để mở lại bảng điều khiển hoặc thoát hoàn toàn.

## 🛠️ Công nghệ sử dụng
* **Python** + **pywebview** (Microsoft Edge WebView2)
* **Windows Native API (`ctypes`)** gắn trực tiếp lớp hình nền vào Desktop (`Progman` / `WorkerW`)
* **pystray** & **Pillow** cho biểu tượng chạy ngầm System Tray
## ⚡ Mẹo tối ưu cho máy cấu hình yếu (RAM 4GB / GPU tích hợp)
Nếu máy của bạn có cấu hình khiêm tốn hoặc cảm thấy hình nền chưa đủ mượt, hãy áp dụng nhanh các thiết lập sau:
* **Giảm mức FPS xuống `15` hoặc `30`:** Giúp giảm tải đáng kể cho CPU và GPU tích hợp mà hình nền vẫn trôi mượt mắt.
* **Kéo thanh Tốc độ về `0.5x` – `0.8x`:** Chuyển động chậm rãi giúp mắt không thấy cảm giác khựng khung hình khi chạy ở mức 15 FPS.
* **Ưu tiên hiệu ứng siêu nhẹ:** Chọn **Đồng hồ (`Clock`)**, **Sóng biển (`Waves`)**, hoặc **Đom đóm (`Firefly`)** (ít hạt đồ họa hơn so với *Bay trong vũ trụ* hay *Mạng lưới hạt*).
* **Dùng video chuẩn HD / Full HD:** Nếu tự thêm video cá nhân, nên chọn độ phân giải `720p` hoặc `1080p` (tránh video 2K/4K).
* **Ẩn cửa sổ điều khiển:** Luôn bấm nút **`X`** để thu nhỏ bảng điều khiển xuống khay hệ thống (System Tray) sau khi chọn xong hình nền nhằm tiết kiệm tối đa RAM.
## 🗺️ Lộ trình phát triển (Roadmap)
* [x] **Windows (v2.0.0 Stable):** Hoàn thiện chạy ngầm System Tray, tự khởi động cùng Windows, tối ưu 0% CPU/GPU.
* [x] **macOS (`.dmg` / `.app`):** Đang nghiên cứu tích hợp lớp hình nền Desktop thông qua Cocoa API (`pyobjc`).
* [x] **Linux (`.AppImage`):** Hỗ trợ môi trường X11/Wayland bằng WebKit2GTK.
* [ ] **Android (`.apk`):** Chuyển đổi lõi hiệu ứng Canvas sang `WallpaperService` nhẹ cho điện thoại.
* [ ] **iOS (`.ipa`):** Phiên bản chế độ màn hình chờ / xuất Live Wallpaper.

