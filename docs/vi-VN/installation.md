---
title: Cài đặt
description: Cài đặt argvus-ai và tìm hiểu cách mỗi tác nhân được cung cấp.
---

## Cài đặt gói

Trên Arch Linux với các kho ARGVUS được cấu hình, một khi `argvus-ai` được xuất bản ở đó:

```sh
sudo pacman -S argvus-ai
```

Gói yêu cầu `argvus`, `argvus-ferret`, `bash`, `kitty`, `jq`, `curl`, `opencode`, `openai-codex`, `qwen-code` và `gemini-cli`.

## Tích hợp máy tính để bàn

Sử dụng các gói `argvus-hyprland` và `argvus-shell` đã được cập nhật. Hyprland tải mô-đun Lua tùy chọn được cung cấp bởi `argvus-ai`. Hook Pacman của tích hợp này làm mới cấu hình hệ thống tiêu chuẩn sau khi cài đặt hoặc gỡ bỏ. Một cấu hình root tùy chỉnh hoặc việc tự động tải lại bị vô hiệu hóa có thể yêu cầu việc tải lại rõ ràng. Các ghi đè phím tắt cá nhân hiện có vẫn giữ quyền ưu tiên.

Máy chiếu `argvus-appearance` được cập nhật giữ lại mô-đun thanh tác vụ và tuân thủ **Trung tâm điều khiển > Giao diện > Thanh tác vụ > Biểu tượng > Mô-đun tùy chọn > Tác nhân AI**. Tùy chọn này được bật theo mặc định; nhấp **Áp dụng** sau khi thay đổi. Bật nó không cài đặt các tác nhân.

## Sử dụng Claude Code lần đầu

Claude Code được cài đặt khi chọn lần đầu bằng trình cài đặt chính thức của Anthropic (`https://claude.ai/install.sh`). Trình cài đặt chạy với tư cách người dùng hiện tại và đặt tệp thực thi gốc tại `~/.local/bin/claude`; cài gói, kiểm tra trạng thái hoặc hủy bộ chọn sẽ không tải xuống.

## Xóa

```sh
sudo pacman -R argvus-ai
```

Dữ liệu tác nhân, cài đặt và thông tin xác thực của người dùng được giữ lại.

Gói AI ARGVUS không cài đặt các tác nhân bên ngoài tại thời điểm cài đặt gói. Hermes, Cursor CLI và Kimi cài đặt trong lần khởi chạy đầu tiên; dữ liệu người dùng của họ vẫn nằm ngoài gói. Xem hướng dẫn sử dụng để biết hướng dẫn gỡ bỏ.

Gói `gemini-cli` từ Arch Extra được cài làm phụ thuộc `argvus-ai`; không cần cài riêng bằng npm.
