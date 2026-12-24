---
title: Cách sử dụng và khắc phục sự cố
description: Chọn tác nhân, điều khiển biểu tượng thanh tác vụ và chẩn đoán các tích hợp bị thiếu.
---

## Mở một tác nhân

Nhấn **SUPER + A**, nhấp vào biểu tượng robot trên thanh tác vụ hoặc chọn mục tác nhân trong trình khởi chạy ứng dụng. Khi khả dụng, ARGVUS Ferret xuất hiện trước các tác nhân lập trình. Ferret đến từ gói `argvus-ferret`, gói sở hữu mục trên màn hình của nó. Claude Code có thể được cài đặt lần đầu qua trình cài đặt chính thức của Anthropic nếu có `curl` và `bash`; **Esc** đóng bộ chọn mà không khởi chạy hoặc tải xuống gì. Bộ chọn hiển thị các tệp thực thi OpenCode và Codex hiện có. Bộ chọn hiển thị các tệp thực thi OpenCode và Codex hiện có.

Thiết bị đầu cuối kế thừa thư mục làm việc của người gọi; khởi chạy đồ họa thường bắt đầu từ thư mục chính của phiên. Bắt đầu một tác nhân từ thiết bị đầu cuối của dự án khi bạn cần một thư mục làm việc cụ thể.

Khi chọn Ferret trong bộ chọn GTK, ứng dụng mở trong cùng khung Kitty nổi được căn giữa như các tác nhân khác (1399 × 920). Chín mục desktop của tác nhân sử dụng cùng biểu tượng thương hiệu như trong bộ chọn.

## Khả năng hiển thị của thanh tác vụMở **Trung tâm điều khiển > Giao diện > Thanh tác vụ > Biểu tượng > Mô-đun tùy chọn**, bật **Tác nhân AI**, sau đó **Áp dụng**. Robot thuộc về `group/right-2`; nếu ngăn của nó bị thu gọn, hãy mở rộng nhóm tiện ích. Tùy chọn là `/taskbar/icons/ai_agents_enabled`, mặc định là true, và vẫn giữ sau khi tái tạo. Nó chỉ kiểm soát biểu tượng: các lối tắt và mục trên màn hình vẫn khả dụng. Khả năng sẵn sàng khi chạy vẫn có thể ẩn một biểu tượng đã bật.

## Các lệnh chẩn đoán

```sh
argvus-ai list
argvus-ai status
argvus-ai status --check
argvus-ai menu
argvus-ai launch opencode
argvus-ai launch codex
argvus-ai launch claude
```

`list` chỉ báo cáo các tác nhân đã cài đặt. `status` xuất JSON của Taskbar, trong khi `status --check` báo cáo liệu có tùy chọn menu đã cài đặt hoặc có thể cài đặt thông qua trạng thái thoát của nó. Chỉ việc chọn/khởi chạy Claude mới có thể bắt đầu cài đặt; `run-claude` là điểm vào terminal nội bộ.

Nếu cài đặt Claude không thành công, hãy kiểm tra lỗi trong terminal và kết nối mạng, rồi chọn lại Claude. Trình cài đặt chính thức chạy với tư cách người dùng của bạn và đặt `claude` tại `~/.local/bin/claude`; trình khởi chạy thêm thư mục đó vào PATH của tiến trình được mở mà không sửa tệp khởi động shell. OpenCode và Codex được tìm thấy qua PATH của phiên đồ họa, không dùng bí danh shell hoặc tập lệnh khởi động tương tác.

Quay lại [AI Agents](/docs/argvus-ai/). Các tác nhân

mở trong một cửa sổ Kitty nổi được căn giữa có tiêu đề `ARGVUS AI Agent`, với đầu và chân trang ARGVUS. Nhấn **Ctrl + E** để đóng cửa sổ tác nhân. Phím tắt này được khung giữ; Esc và Ctrl+C vẫn có sẵn cho tác nhân.

Hồ sơ Kitty chuyên dụng `ai-agents` ẩn các tab và xóa các phím tắt thừa kế cho tab, chia cửa sổ và toàn màn hình. Các phím tắt Clipboard Ctrl+Shift+C và Ctrl+Shift+V vẫn có sẵn. Cấu hình được tạo ra của nó là `kitty-tui/kitty-ai-agents.conf` dưới thư mục cache ARGVUS. Gói module Hyprland nổi và căn giữa cửa sổ với lớp `argvus-ai` ở 1399 × 920.

## Gỡ cài đặt tác nhân

`argvus-ai list` hiển thị các tác nhân đã cài đặt. Chạy `argvus-ai uninstall`, chọn bản cài Hermes, Cursor CLI hoặc Kimi do ARGVUS quản lý rồi xác nhận gỡ bỏ. Bạn cũng có thể chạy trực tiếp `argvus-ai uninstall hermes`, `argvus-ai uninstall cursor` hoặc `argvus-ai uninstall kimi`. Các bản cài bên ngoài ARGVUS không bị thay đổi, ngoại trừ Cursor CLI cũ được lệnh Cursor chỉ định nhận diện nếu `~/.local/bin/agent` trỏ đến bên trong `~/.local/share/cursor-agent/versions/`. Hermes dùng trình gỡ chính thức. Tệp thực thi Cursor và Kimi được xóa, còn thiết lập, phiên và thông tin xác thực của người dùng được giữ lại.

Kiểm tra bằng `argvus-ai list`; chạy `argvus-ai launch gemini` hoặc chọn trong menu. Xác thực Google trong Gemini CLI.

Bộ chọn GTK hiển thị các tác nhân theo dạng lưới. Dùng phím mũi tên để di chuyển, `/` để tìm theo tên, mô tả hoặc từ khóa theo ngôn ngữ hiện tại, `Enter` để mở và `Esc` để đóng.

Nhấp biểu tượng bộ nhớ tạm hoặc tác nhân AI trên thanh tác vụ để mở bảng. Nhấp lại cùng biểu tượng để đóng.

### TUI

```sh
argvus ai-agents --tui
argvus-ai uninstall --tui
```

Bộ chọn trong terminal hiển thị ô tìm kiếm, danh sách tác nhân kèm bộ đếm, và bảng Chi tiết gồm mô tả tác nhân đang chọn cùng nút **Chạy**. Phím mũi tên di chuyển lựa chọn, văn bản gõ vào sẽ lọc danh sách, và `Enter` chạy tác nhân đang chọn. Văn bản dán vào sẽ đi vào ô tìm kiếm. Với chuột, nhấp vào tác nhân để chọn, nhấp **Chạy** để khởi động, và lăn bánh xe trên danh sách để cuộn. Trong `argvus-ai uninstall --tui`, `Enter` yêu cầu xác nhận và `Esc` hủy xác nhận.
