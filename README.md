# 🖼️ Gar Live Wallpaper

Ứng dụng hình nền động siêu nhẹ, tối ưu tài nguyên dành cho **Windows 10 / Windows 11**.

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
