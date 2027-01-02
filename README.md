# 🖼️ Gar Live Wallpaper

Ứng dụng hình nền động siêu nhẹ, tối ưu tài nguyên dành cho **Windows 10 / Windows 11 / Linux / macOS 12 (Monterey) trở lên**.

# Trang web tải chính thức
``https://w5f5rc6sm2-jpg.github.io/Gar-live-wallpaper/
``

## 📸 Giao diện & Hiệu năng thực tế

<p align="center">
<img width="1365" height="767" alt="image" src="https://github.com/user-attachments/assets/4188cfc6-b44d-48b1-a120-7bbdf59dd0ae" />

</p>

<p align="center">
  <b>Mức tiêu thụ tài nguyên thực tế trên Task Manager (0% CPU • 1,5% RAM • 0% GPU • Rất thấp):</b><br><br>
 <img width="561" height="34" alt="image" src="https://github.com/user-attachments/assets/6c52371e-e34c-4a99-8704-ae3d9bba4c83" />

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
* **Tùy chỉnh linh hoạt:** Chỉnh tốc độ chuyển động (`0.2x – 3.0x`) và giới hạn **FPS (15 / 30 / 60)** theo cấu hình máy.
* **Chạy ngầm gọn nhẹ (System Tray):** Bấm nút `X` để ẩn cửa sổ xuống khay hệ thống ở góc phải thanh Taskbar mà hình nền vẫn chạy mượt mà.



## 🛠️ Công nghệ sử dụng

* **Python** + **pywebview** (Microsoft Edge WebView2)
* **Windows Native API (`ctypes`)** gắn trực tiếp lớp hình nền vào Desktop (`Progman` / `WorkerW`)
* **pystray** & **Pillow** cho biểu tượng chạy ngầm System Tray

## ⚡ Mẹo tối ưu cho máy cấu hình yếu (RAM 4GB / GPU tích hợp)

Nếu máy của bạn có cấu hình khiêm tốn hoặc cảm thấy hình nền chưa đủ mượt, hãy áp dụng nhanh các thiết lập sau:

* **Giảm mức FPS xuống 15 hoặc 30:** Giúp giảm tải đáng kể cho CPU và GPU tích hợp mà hình nền vẫn trôi mượt mắt.
* **Kéo thanh Tốc độ về 0.5x – 0.8x:** Chuyển động chậm rãi giúp mắt không thấy cảm giác khựng khung hình khi chạy ở mức 15 FPS.
* **Ưu tiên hiệu ứng siêu nhẹ:** Chọn **Đồng hồ (`Clock`)**, **Sóng biển (`Waves`)**, hoặc **Đom đóm (`Firefly`)** (ít hạt đồ họa hơn so với *Bay trong vũ trụ* hay *Mạng lưới hạt*).
* **Dùng video chuẩn HD / Full HD:** Nếu tự thêm video cá nhân, nên chọn độ phân giải 720p hoặc 1080p (tránh video 2K/4K).
* **Ẩn cửa sổ điều khiển:** Luôn bấm nút **`X`** để thu nhỏ bảng điều khiển xuống khay hệ thống (System Tray) sau khi chọn xong hình nền nhằm tiết kiệm tối đa RAM.


## 🗺 Lộ trình phát triển (Roadmap)

- [x] **Windows (v2.0.0 Stable):** Chạy ngầm khay hệ thống, khởi động cùng Windows và tối ưu CPU/GPU.
- [x] **macOS & Linux:** Hỗ trợ môi trường desktop cho macOS 12+ và các bản phân phối Linux.
- [ ] **Android & iOS:** Đưa hiệu ứng hình nền động sang nền tảng di động.
- [ ] **Phiên bản v3.0.0 Stable (Dự kiến 01/06/2027):** Nâng cấp tính năng, mở rộng hỗ trợ đa nền tảng và chính thức ngừng trang web tải rời (chuyển toàn bộ sang GitHub Releases).
- [ ] **Thế hệ K2 (Dự kiến năm 2028):**
  - **Giao diện mới:** Thiết kế lại bảng điều khiển hiện đại, trực quan và mượt mà hơn.
  - **Nâng cao bảo mật:** Tăng cường bảo vệ và kiểm duyệt an toàn khi tải nguồn hình nền từ bên ngoài.
  - **Tự động sửa lỗi:** Tự nhận diện và phục hồi lớp nền khi hệ thống gặp sự cố hiển thị.
  - **Tự động cập nhật (Mặc định TẮT):** Cho phép người dùng chủ động bật/tắt hoặc kiểm tra phiên bản mới thủ công, không chạy ngầm gây nặng máy.
  - **Báo lỗi nhanh:** Tích hợp nút gửi phản hồi và nhật ký lỗi trực tiếp tới nhà phát triển.
- [ ] **Thế hệ K2 (Dự kiến năm 2028):**
  - **Giao diện mới:** Thiết kế lại bảng điều khiển hiện đại, trực quan và mượt mà hơn.
  - **Nâng cao bảo mật:** Tăng cường bảo vệ và kiểm duyệt an toàn khi tải nguồn hình nền từ bên ngoài.
  - **Tự động sửa lỗi:** Tự nhận diện và phục hồi lớp nền khi hệ thống gặp sự cố hiển thị.
  - **Tự động cập nhật (Mặc định TẮT):** Cho phép người dùng chủ động bật/tắt hoặc kiểm tra phiên bản mới thủ công, không chạy ngầm gây nặng máy.
  - **Báo lỗi nhanh:** Tích hợp nút gửi phản hồi và nhật ký lỗi trực tiếp tới nhà phát triển.


## 📥 Tải về và sử dụng

Truy cập mục **Releases** ở cột bên phải trang này để tải phiên bản **Stable** mới nhất tương ứng với hệ điều hành của bạn:

### 🪟 Windows 10 / Windows 11
1. Tải về file **`gar live wallpaper.exe`** trong bản phát hành mới nhất (`v2.0.0 Stable`).
2. Mở trực tiếp file `.exe` để sử dụng ngay (không cần cài đặt thêm môi trường).
3. Bấm nút **X** để thu nhỏ bảng điều khiển xuống khay hệ thống (System Tray) ở góc phải Taskbar; chuột phải vào biểu tượng ở khay để mở lại hoặc thoát hoàn toàn.

### 🐧 Linux (Ubuntu / Debian / Mint...)
1. Tải về file **`Gar-Live-Wallpaper-Linux`** (hoặc bản `.AppImage` trong mục Releases).
2. Mở **Terminal** tại thư mục chứa file, cấp quyền thực thi và khởi chạy:
   ```bash
   chmod +x Gar-Live-Wallpaper-Linux && ./Gar-Live-Wallpaper-Linux
   ```
   *(Nếu máy chưa có sẵn thư viện giao diện cho WebView, cài thêm bằng lệnh: `sudo apt install -y python3-gi gir1.2-gtk-3.0 gir1.2-webkit2-4.1`)*

### 🍎 macOS 12 (Monterey) trở lên
1. Tải về file nén dành cho **macOS (`.zip` hoặc `.dmg`)** trong mục Releases và giải nén.
2. Kéo ứng dụng **Gar Live Wallpaper** vào thư mục **Applications** (hoặc mở trực tiếp).
3. Nếu macOS hiển thị cảnh báo bảo mật từ nhà phát triển bên ngoài, hãy **chuột phải (hoặc giữ Control + bấm chuột)** vào biểu tượng ứng dụng -> chọn **Open** -> bấm **Open** để xác nhận.



