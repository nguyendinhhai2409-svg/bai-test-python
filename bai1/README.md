# Bài 1: Tìm hai phần tử có tổng bằng K

## 1. Bài toán
Cho danh sách gồm N số nguyên và một số nguyên K. Tìm hai phần tử ở hai vị trí khác nhau
sao cho tổng bằng K. Nếu tìm thấy thì in ra hai index (bắt đầu từ 0), nếu không thì in `-1`.
Nếu có nhiều đáp án, in một đáp án bất kỳ.

## 2. Ý tưởng giải thuật
Dùng một dictionary `seen` để ghi nhớ các số đã gặp (`giá trị -> index`).
Duyệt mảng một lần từ trái sang phải. Với phần tử `x` ở vị trí `j`:

1. Tính số cần ghép cặp: `k - x`.
2. Nếu số đó đã có trong `seen` (ở index `i`) thì in `i j` rồi dừng.
3. Nếu chưa, lưu `x` vào `seen` (chỉ lưu lần đầu) rồi sang phần tử tiếp theo.

Duyệt hết mà không thấy cặp nào thì in `-1`.

**Vì sao đúng**
- Luôn tra `seen` **trước** khi lưu phần tử hiện tại, nên hai index luôn khác nhau
  và không bao giờ dùng một phần tử hai lần.
- Mọi cặp `(i, j)` với `i < j` đều được phát hiện ở bước `j`, vì lúc đó phần tử `i`
  đã nằm sẵn trong `seen`.
- Số âm, số 0 và các giá trị trùng nhau (ví dụ K = 8, mảng `4 4` cho `0 1`) đều được xử lý đúng.
- Python 3 dùng số nguyên có độ dài tùy ý nên không bị tràn số khi tính `k - x`
  với K, Ai đến 2·10^9.

**Vì sao dùng dictionary**
Tra cứu và thêm phần tử vào dictionary mất trung bình O(1). Nếu dùng hai vòng lặp
lồng nhau (O(N²)) thì với N = 10^6 sẽ chạy quá lâu.

## 3. Độ phức tạp
- **Thời gian:** O(N), duyệt mảng một lần, mỗi bước tra và thêm dictionary O(1) trung bình.
- **Bộ nhớ:** O(N), dictionary `seen` và danh sách `a` đều có tối đa N phần tử.

Đo thực tế với N = 10^6, K = 2·10^9 (không có cặp nào): chạy khoảng 0,6 giây,
bộ nhớ đỉnh khoảng 210 MB (số liệu có thể khác tùy máy).

## 4. Cách chạy
Yêu cầu: Python 3, không cần thư viện ngoài.

````````````
cd bai1
python main.py
````````````

Chương trình đọc `input.txt` và ghi kết quả vào `output.txt` (cùng thư mục với `main.py`).

## 5. Định dạng dữ liệu
**Input (`input.txt`)**
- Dòng 1: hai số nguyên `N` và `K`.
- Dòng 2: `N` số nguyên `A1, A2, ..., AN`.

**Output (`output.txt`)**
- Tìm thấy: hai index `i j` cách nhau bởi dấu cách.
- Không tìm thấy: `-1`.

Giới hạn: 1 ≤ N ≤ 10^6, -10^9 ≤ Ai ≤ 10^9, -2·10^9 ≤ K ≤ 2·10^9.

## 6. Ví dụ
Input:
````````````
10 1847392617
305749118 962184305 -41920 700000000 456789012 -999999999 1000000000 250000000 885208312 12
````````````
Output:
````````````
1 8
````````````
Giải thích: A[1] + A[8] = 962184305 + 885208312 = 1847392617.

Ví dụ không có đáp án:
```````````
3 100
1 2 3
```````````
Output:
```````````
-1
```````````

## 7. Cấu trúc thư mục
```
bai1/
├── main.py       # Tệp chạy chương trình chính
├── input.txt     # Chứa dữ liệu đầu vào
├── output.txt    # Chứa dữ liệu đầu ra
└── README.md     #Tài liệu hướng dẫn
```