# Nhật thực Thăng Long

Trang web: https://tuongphanbase.github.io/nhat-thuc-thang-long/

Đại Việt sử ký toàn thư chép 90 lần nhật thực, từ năm 204 trước Công nguyên đến năm 1774. Trang này tính lại vị trí mặt trời và mặt trăng từng lần để xem hôm đó ở Thăng Long có thấy thật không.

| Kết quả | Số lần |
|---|---|
| Có thấy thật | 53 |
| Có thấy, nhưng sử lệch ngày hoặc tháng | 8 |
| Có nhật thực, nhưng Thăng Long không thấy | 12 |
| Không có nhật thực nào | 13 |
| Là nguyệt thực, chép nhầm thành nhật thực | 3 |
| Sử ghi là báo mà không ứng | 1 |

## Chạy trang

Trang tĩnh, không cần dựng, không gọi ra ngoài. Mở `index.html` hoặc bật GitHub Pages ở nhánh main, thư mục gốc.

- `index.html`, `kieu.css`, `trang.js`: trang. `trang.js` tính độ khuyết tại chỗ từ các yếu tố Bessel.
- `du-lieu.js`: 90 lần sử chép và 304 nhật thực, do `nguon/gop.py` sinh ra.
- `phong/`: phông chữ đã cắt gọn, kèm giấy phép OFL.

## Tính lại từ đầu

Cần Python 3, `numpy`, `skyfield`, `jplephem` và dữ liệu DE406 dạng `.npy` trong gói `de406` 1997.1 trên PyPI. Chỉ cần giải nén gói này, không cần cài.

```
cd nguon
export DE406=/đường/dẫn/tới/de406-1997.1/de406
python3 danhmuc.py      # mọi nhật thực từ năm -210 đến 1800, tính tại Hà Nội
python3 gop.py          # ghép với ghi-chep.tsv, ghi ra ../du-lieu.js
```

`kiem_nasa.py` và `sosanh.py` so kết quả với máy tính nhật thực của NASA ở hai thế kỷ (73 lần, trùng cả 73).

## Điều cần biết

- Bản dịch tiếng Việt do Claude dịch từ chữ Hán, chưa có người chuyên môn soát.
- Chữ Hán lấy từ bản gõ trên Wikisource, chưa đối chiếu ảnh bản khắc.
- Sử nhà Thanh chưa được tra, nên từ năm 1637 không có câu đối chiếu.
- Đã có học giả làm việc này trước: Okazaki Akira, "Solar and Lunar Eclipse Records in Vietnam from Ancient Times Through to the Nineteenth Century", Springer, 2021, doi 10.1007/978-3-030-62777-5_4. Trang này làm độc lập, chưa đọc được bài ấy.

## Nguồn và giấy phép

Xem `GIAY-PHEP.md`.
