# BÁO CÁO LỖI (BUG REPORT) - Toolshop BUGGY

Một lỗi được tính khi thỏa mãn: chạy xanh trên PROD, chạy đỏ trên BUGGY, có đầy đủ bằng chứng đính kèm (trace hoặc ảnh chụp màn hình), và mô tả rõ được kết quả mong đợi cùng kết quả thực tế. Nhiều test cùng đỏ do một nguyên nhân gốc chỉ tính là 1 lỗi.

Lệnh chạy: `BASE_URL=https://with-bugs.practicesoftwaretesting.com API_URL=https://api-with-bugs.practicesoftwaretesting.com ROUTE_PREFIX=/# pytest --tracing retain-on-failure --screenshot only-on-failure --html=report-buggy.html --self-contained-html`, ngày 01/12/2026, `<mã-commit>`

| Mã lỗi | Chức năng | Tiêu đề lỗi | Mức độ | Test phát hiện |
|---|---|---|---|---|
| BUG-001 | API Tìm kiếm sản phẩm | `GET /products/search?q=wrench` trả về cả các sản phẩm không liên quan | Trung bình | `tests/api/test_products_api.py::test_products_search_returns_only_matching_names[wrench]` |
| BUG-002 | Giỏ hàng | Thành tiền từng dòng sản phẩm hiển thị `$00.00` thay vì `đơn giá × số lượng` | Cao | `tests/ui/test_cart.py::test_cart_line_total_equals_unit_price_times_quantity` |
| BUG-003 | Giỏ hàng | Mất nút "Continue Shopping" trên trang giỏ hàng / thanh toán | Trung bình | `tests/ui/test_cart.py::test_cart_continue_shopping_returns_to_product_list` |
| BUG-004 | Đăng nhập | Bỏ trống form đăng nhập hiện thông báo lỗi chung thay vì báo lỗi từng trường bắt buộc | Trung bình | `tests/ui/test_login.py::test_login_empty_form_shows_required_field_errors` |
| BUG-005 | Tìm kiếm / Trạng thái rỗng | Thiếu thông báo `no-results` (`There are no products found.`) khi không có sản phẩm | Thấp | `tests/ui/test_search.py::test_search_unknown_keyword_shows_no_results` |
| BUG-006 | Chi tiết sản phẩm / Giỏ hàng | Thêm sản phẩm vào giỏ hiển thị thông báo Toast lỗi `"Oeps, something went wrong."` | Cao | `tests/ui/test_smoke.py::test_smoke_add_claw_hammer_to_cart` |

---

## BUG-001 - `GET /products/search?q=wrench` trả về cả các sản phẩm không liên quan

- **Chức năng:** API Tìm kiếm sản phẩm
- **Môi trường:** https://api-with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Các bước tái hiện:**
  1. Gửi yêu cầu `GET` tới `https://api-with-bugs.practicesoftwaretesting.com/products/search?q=wrench` với header `Accept: application/json`.
  2. Kiểm tra trường `name` của toàn bộ sản phẩm trong mảng `data` trả về.
- **Kết quả mong đợi:** HTTP `200` và tên của tất cả sản phẩm trả về đều chứa từ khóa `"wrench"` (không phân biệt hoa thường).
- **Kết quả thực tế:** HTTP `200`, nhưng danh sách trả về chứa cả các sản phẩm không có từ khóa tìm kiếm: `['Adjustable Wrench', 'Angled Spanner', 'Phillips Screwdriver', 'Circular Saw']`.
- **Test phát hiện:** `tests/api/test_products_api.py::test_products_search_returns_only_matching_names[wrench]`
- **Bằng chứng:** `docs/screenshots/BUG-001.png`, trace nằm trong artifact `report-buggy`
- **Ghi chú:** Các test đỏ khác cùng nguyên nhân: không có.

---

## BUG-002 - Thành tiền từng dòng sản phẩm hiển thị `$00.00` thay vì `đơn giá × số lượng`

- **Chức năng:** Giỏ hàng
- **Môi trường:** https://with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Các bước tái hiện:**
  1. Truy cập `https://with-bugs.practicesoftwaretesting.com/#/`.
  2. Mở trang chi tiết sản phẩm **Combination Pliers** (đơn giá `$14.15`), chỉnh số lượng thành `2` và bấm **Add to cart**.
  3. Chuyển sang trang giỏ hàng (`/#/checkout`) và kiểm tra cột **Total** của dòng sản phẩm vừa thêm.
- **Kết quả mong đợi:** Thành tiền của dòng sản phẩm hiển thị `$28.30` (`14.15 × 2`).
- **Kết quả thực tế:** Thành tiền của dòng sản phẩm hiển thị `$00.00` (`0.0`), mặc dù dòng tổng cộng (Total) phía dưới vẫn tính đúng là `$28.30`.
- **Test phát hiện:** `tests/ui/test_cart.py::test_cart_line_total_equals_unit_price_times_quantity`
- **Bằng chứng:** `docs/screenshots/BUG-002.png`, trace nằm trong artifact `report-buggy`
- **Ghi chú:** Các test đỏ khác cùng nguyên nhân:
  - `tests/bdd/test_bdd_cart.py::test_add_products_to_the_shopping_cart_and_verify_prices[Combination Pliers-1]`
  - `tests/bdd/test_bdd_cart.py::test_add_products_to_the_shopping_cart_and_verify_prices[Claw Hammer-3]`

---

## BUG-003 - Mất nút "Continue Shopping" trên trang giỏ hàng / thanh toán

- **Chức năng:** Giỏ hàng
- **Môi trường:** https://with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Các bước tái hiện:**
  1. Truy cập `https://with-bugs.practicesoftwaretesting.com/#/`.
  2. Mở sản phẩm **Hammer** và bấm **Add to cart**.
  3. Chuyển sang trang giỏ hàng (`/#/checkout`) và tìm nút **Continue Shopping** (`data-test="continue-shopping"`).
- **Kết quả mong đợi:** Nút **Continue Shopping** (`data-test="continue-shopping"`) hiển thị ở góc dưới bên trái bảng giỏ hàng và khi bấm vào sẽ quay lại danh sách sản phẩm.
- **Kết quả thực tế:** Nút **Continue Shopping** bị biến mất khỏi giao diện trang giỏ hàng (`TimeoutError: Locator.click: Timeout 30000ms exceeded. waiting for get_by_test_id("continue-shopping")`).
- **Test phát hiện:** `tests/ui/test_cart.py::test_cart_continue_shopping_returns_to_product_list`
- **Bằng chứng:** `docs/screenshots/BUG-003.png`, trace nằm trong artifact `report-buggy`
- **Ghi chú:** Các test đỏ khác cùng nguyên nhân: không có.

---

## BUG-004 - Bỏ trống form đăng nhập hiện thông báo lỗi chung thay vì báo lỗi từng trường bắt buộc

- **Chức năng:** Xác thực / Đăng nhập
- **Môi trường:** https://with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Các bước tái hiện:**
  1. Truy cập trang đăng nhập `https://with-bugs.practicesoftwaretesting.com/#/auth/login`.
  2. Để trống cả hai ô **Your E-mail** và **Your password**.
  3. Bấm nút **Login**.
- **Kết quả mong đợi:** Hiển thị thông báo lỗi kiểm tra hợp lệ riêng cho từng trường (`Email is required` tại `data-test="email-error"` và `Password is required` tại `data-test="password-error"`).
- **Kết quả thực tế:** Không xuất hiện thông báo lỗi dưới từng ô nhập liệu; hệ thống chỉ hiển thị một dòng thông báo chung `"Invalid email or password"` bên dưới nút đăng nhập.
- **Test phát hiện:** `tests/ui/test_login.py::test_login_empty_form_shows_required_field_errors`
- **Bằng chứng:** `docs/screenshots/BUG-004.png`, trace nằm trong artifact `report-buggy`
- **Ghi chú:** Các test đỏ khác cùng nguyên nhân: không có.

---

## BUG-005 - Thiếu thông báo `no-results` (`There are no products found.`) khi không có sản phẩm

- **Chức năng:** Tìm kiếm sản phẩm / Trạng thái danh sách rỗng
- **Môi trường:** https://with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Các bước tái hiện:**
  1. Truy cập `https://with-bugs.practicesoftwaretesting.com/#/`.
  2. Nhập từ khóa không tồn tại `zzz-no-such-tool` vào ô tìm kiếm và bấm tìm kiếm.
- **Kết quả mong đợi:** Hiển thị phần tử `data-test="no-results"` với nội dung chính xác là `"There are no products found."`.
- **Kết quả thực tế:** Phần tử `data-test="no-results"` không tồn tại trong DOM; giao diện chỉ hiển thị dòng chữ `"0 products found for 'zzz-no-such-tool'"`.
- **Test phát hiện:** `tests/ui/test_search.py::test_search_unknown_keyword_shows_no_results`
- **Bằng chứng:** `docs/screenshots/BUG-005.png`, trace nằm trong artifact `report-buggy`
- **Ghi chú:** Các test đỏ khác cùng nguyên nhân:
  - `tests/ui/test_network.py::test_home_with_empty_product_list_shows_no_results`

---

## BUG-006 - Thêm sản phẩm vào giỏ hiển thị thông báo Toast lỗi `"Oeps, something went wrong."`

- **Chức năng:** Chi tiết sản phẩm / Giỏ hàng
- **Môi trường:** https://with-bugs.practicesoftwaretesting.com (xanh trên PROD)
- **Các bước tái hiện:**
  1. Truy cập `https://with-bugs.practicesoftwaretesting.com/#/`.
  2. Mở sản phẩm **Claw Hammer** (`/#/product/8`), tăng số lượng lên `3` và bấm **Add to cart**.
  3. Quan sát thông báo Toast bật lên ở góc trên bên phải màn hình.
- **Kết quả mong đợi:** Hiển thị thông báo Toast thành công có nội dung `"Product added to shopping cart"`.
- **Kết quả thực tế:** Hệ thống bật lên thông báo Toast báo lỗi màu đỏ (`class="toast bg-danger ..."`) với nội dung `" Oeps, something went wrong. "`.
- **Test phát hiện:** `tests/ui/test_smoke.py::test_smoke_add_claw_hammer_to_cart`
- **Bằng chứng:** `docs/screenshots/BUG-006.png`, trace nằm trong artifact `report-buggy`
- **Ghi chú:** Các test đỏ khác cùng nguyên nhân: không có.

---

## Các test đỏ không tính vào báo cáo lỗi (Phân loại ngoại lệ)

Hai test case chạy đỏ dưới đây trên BUGGY xuất phát từ **sự khác biệt về kiến trúc/môi trường** giữa bản PROD và bản BUGGY (sprint 5 cũ), không phải lỗi chức năng của ứng dụng nên được loại khỏi danh sách tính điểm lỗi:

| Tên Test | Phân loại | Lý do loại trừ |
|---|---|---|
| `tests/api/test_carts_api.py::test_cart_add_product_quantity_two_is_stored` | Khác môi trường | Yêu cầu `POST /carts` trả về mã `404 Not Found` (`{"message":"Resource not found"}`) do phiên bản backend cũ của BUGGY xử lý giỏ hàng phía trình duyệt, chưa hỗ trợ các endpoint `/carts` trên server. |
| `tests/ui/test_account.py::test_account_logged_in_user_sees_account_page` | Khác môi trường | Bản BUGGY lưu token đăng nhập trong `sessionStorage` thay vì `localStorage`, dẫn đến fixture `storage_state` của Playwright không giữ được phiên đăng nhập và bị chuyển hướng về `/#/auth/login`. |