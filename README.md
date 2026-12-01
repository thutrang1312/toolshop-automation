
# Toolshop Automation

[![CI](https://github.com/thutrang1312/toolshop-automation/actions/workflows/ci.yml/badge.svg)](https://github.com/thutrang1312/toolshop-automation/actions/workflows/ci.yml)

Dự án kiểm thử tự động website Toolshop bằng Python, pytest, Playwright và
pytest-bdd. Bộ kiểm thử gồm UI, API, BDD và GitHub Actions.

## Phân công công việc

| Thành viên | Nhiệm vụ chính |
|---|---|
| **Trang** | Khởi tạo repo, cấu hình `conftest.py` & CI (PROD/BUGGY), viết test UI (Smoke, Login, Search, Contact), lập [báo cáo lỗi](docs/BUG_REPORT.md) và kiểm chứng test AI. |
| **Dung** | Hoàn thiện Page Object; viết kiểm thử UI cho Giỏ hàng, Tài khoản và giả lập mạng (Network mocking). |
| **Giang** | Xây dựng kiểm thử API (`products`, `carts`), kịch bản BDD (`pytest-bdd`), cấu hình CI đa trình duyệt và tài liệu Trace Viewer. |

## Cài đặt và chạy

### Cài đặt trên máy cá nhân

Yêu cầu: Python 3.12, Git và kết nối Internet.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m playwright install
Copy-Item .env.example .env
```

Mở `.env` để chọn môi trường bên dưới. Không commit file `.env` vì file này
có thể chứa token.

### Chạy trên PROD

Trong `.env`, dùng các giá trị PROD:

```dotenv
BASE_URL=https://practicesoftwaretesting.com
API_URL=https://api.practicesoftwaretesting.com
ROUTE_PREFIX=
```

### Chạy trên BUGGY

Trong `.env`, thay các giá trị bằng BUGGY. Trang này dùng hash routing nên cần
`ROUTE_PREFIX=/#`:

```dotenv
BASE_URL=https://with-bugs.practicesoftwaretesting.com
API_URL=https://api-with-bugs.practicesoftwaretesting.com
ROUTE_PREFIX=/#
```

### Chạy test

```powershell
# Toàn bộ test
python -m pytest -v

# Chỉ UI hoặc API
python -m pytest tests/ui -v
python -m pytest tests/api -v

# BDD
python -m pytest tests/bdd -v
```

Có thể chạy một test trên trình duyệt cụ thể bằng `--browser chromium`,
`--browser firefox` hoặc `--browser webkit`. Khi chạy trên BUGGY, một số test
được kỳ vọng sẽ thất bại để phát hiện và ghi nhận lỗi.

## Danh sách test case

| ID | Chức năng | Mô tả / các bước | Dữ liệu | Kết quả mong đợi |
|---|---|---|---|---|
| `test_smoke_search_pliers` | UI - Tìm kiếm | Mở trang chủ, tìm sản phẩm theo từ khóa. | `pliers` | Có sản phẩm; tên mỗi sản phẩm khớp từ khóa. |
| `test_search_unknown_keyword_shows_no_results` | UI - Tìm kiếm | Tìm một từ khóa không tồn tại. | `zzz-no-such-tool` | Hiện `There are no products found.` và không có thẻ sản phẩm. |
| `test_products_sort_price_ascending` | UI - Sắp xếp | Chọn sắp xếp giá tăng dần. | `price,asc` | Danh sách giá được sắp xếp từ thấp đến cao. |
| `test_products_filter_hammer_returns_matching_names` | UI - Lọc | Chọn bộ lọc Hammer và kiểm tra tên sản phẩm. | Danh mục Hammer | Có kết quả và tên tất cả sản phẩm chứa “hammer”. |
| `test_product_detail_shows_correct_name_and_price` | UI - Chi tiết sản phẩm | Mở Claw Hammer và kiểm tra thông tin. | Claw Hammer | Tên hiển thị chính xác; giá hiển thị và lớn hơn 0. |
| `test_smoke_add_claw_hammer_to_cart` | UI - Giỏ hàng | Mở Claw Hammer, thêm số lượng 3. | Claw Hammer, số lượng 3 | Có thông báo thêm thành công; badge giỏ hàng là `3`. |
| `test_cart_line_total_equals_unit_price_times_quantity` | UI - Giỏ hàng | Thêm Combination Pliers rồi đối chiếu thành tiền dòng và tổng giỏ. | Combination Pliers, số lượng 2 | Thành tiền dòng bằng đơn giá nhân số lượng; tổng giỏ bằng tổng các dòng. |
| `test_cart_continue_shopping_returns_to_product_list` | UI - Giỏ hàng | Thêm Hammer, mở giỏ và bấm Continue Shopping. | Hammer | Quay lại danh sách sản phẩm. |
| `test_contact_without_subject_shows_error` | UI - Contact | Điền các trường khác, không chọn Subject, gửi form. | Jane Doe; `jane.doe@example.com` | Lỗi Subject khớp chính xác `Subject is required`. |
| `test_smoke_contact_empty_form` | UI - Contact | Gửi form liên hệ để trống. | Không có | Hiện lỗi `Subject is required` và `Message is required`. |
| `test_login_empty_form_shows_required_field_errors` | UI - Đăng nhập | Gửi form đăng nhập để trống. | Không có | Hiện lỗi bắt buộc cho Email và Password. |
| `test_smoke_login_invalid_credentials` | UI - Đăng nhập | Đăng nhập bằng thông tin không hợp lệ. | Email chưa đăng ký; mật khẩu bất kỳ | Hiện `Invalid email or password`; vẫn ở trang đăng nhập. |
| `test_account_logged_in_user_sees_account_page` | UI - Tài khoản | Mở trang Account trong phiên đã đăng nhập. | Tài khoản từ fixture | URL và thông tin điều hướng Account hiển thị. |
| `test_home_without_images_still_lists_products` | UI - Network | Chặn yêu cầu ảnh rồi mở trang chủ. | Ảnh PNG/JPEG/WebP/AVIF/SVG | Sản phẩm vẫn hiển thị và có yêu cầu ảnh bị chặn. |
| `test_home_with_empty_product_list_shows_no_results` | UI - Network | Giả lập API trả về danh sách sản phẩm rỗng. | `data: []`, `total: 0` | Hiện trạng thái không có kết quả và không có thẻ sản phẩm. |
| `test_add_products_to_the_shopping_cart_and_verify_prices` | BDD - Giỏ hàng | Mở sản phẩm, thêm vào giỏ, đối chiếu giá dòng và tổng tiền. | Combination Pliers × 1; Claw Hammer × 3 | Giỏ có đúng sản phẩm; giá dòng và tổng tiền được tính chính xác. |
| `test_products_first_page_has_pagination_and_product_shape` | API - Products | Gọi `GET /products?page=1`, kiểm tra phân trang và dữ liệu sản phẩm. | Trang 1 | HTTP 200; có các trường phân trang; sản phẩm có ID, tên và giá hợp lệ. |
| `test_products_search_returns_only_matching_names` | API - Tìm kiếm | Gọi `GET /products/search?q=...` và kiểm tra tên kết quả. | `pliers`, `hammer`, `saw`, `wrench` | HTTP 200; có kết quả và mọi tên đều chứa từ khóa tương ứng. |
| `test_products_protected_or_missing_resource_returns_4xx` | API - Lỗi | Gọi endpoint cần xác thực và endpoint sản phẩm không tồn tại. | `/users/me`; `/products/does-not-exist` | Lần lượt trả HTTP 401 và HTTP 404. |
| `test_users_register_empty_body_returns_422_with_field_errors` | API - Đăng ký | Gửi body đăng ký rỗng. | `{}` | HTTP 422; phản hồi có lỗi cho Email và Password. |
| `test_users_me_with_token_returns_own_profile` | API - Tài khoản | Gọi endpoint hồ sơ bằng bearer token. | Token và email từ fixture | HTTP 200; email trả về khớp với tài khoản đã tạo. |
| `test_cart_add_product_quantity_two_is_stored` | API - Giỏ hàng | Tạo giỏ, thêm sản phẩm rồi đọc lại giỏ. | Sản phẩm đầu tiên; số lượng 2 | Có đúng một mục; product ID đúng và quantity bằng 2. |

## Sử dụng AI

AI được dùng để hỗ trợ tạo test; nhóm đã xem lại và chỉnh assertion để kiểm
tra chính xác nội dung lỗi. Người thực hiện cần hiểu và giải thích được từng
dòng test khi vấn đáp.

| Test | Công cụ | AI viết gì | Sai ở đâu | Em sửa thành | Commit |
|---|---|---|---|---|---|
| `test_contact_without_subject_shows_error` | Copilot + pytest-playwright | Tạo test dùng `ContactPage`, gửi form không chọn Subject và kiểm tra lỗi bắt buộc. | `to_contain_text` chỉ kiểm tra chuỗi con, chưa xác nhận toàn bộ nội dung. | `expect(contact.subject_error).to_have_text("Subject is required")` | `36696ea` → `eb92a36` |

## CI và bằng chứng

GitHub Actions chạy test trên Chromium, Firefox và WebKit; workflow hỗ trợ push
lên `main`, Pull Request và chạy thủ công.

### Kết quả CI

![Kết quả CI xanh trên 3 trình duyệt](docs/screenshots/ci-green.png)

### Trace Viewer

![Trace Viewer](docs/screenshots/trace-viewer.png)

## Báo cáo lỗi

Xem [báo cáo lỗi BUGGY](docs/BUG_REPORT.md) để biết mô tả, bước tái hiện,
kết quả mong đợi/thực tế và bằng chứng cho từng lỗi.