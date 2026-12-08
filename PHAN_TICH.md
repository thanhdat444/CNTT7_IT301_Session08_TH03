# PHÂN TÍCH -- CELLPHONES ĐẶT CỌC TRƯỚC

## 1. Mô tả bài toán

Chương trình quản lý danh sách khách hàng đặt cọc trước sản phẩm tại
CellphoneS. Mỗi khách hàng được lưu bằng một mã có dạng `KH` và ba chữ
số, ví dụ `KH101`.

Danh sách được cài đặt bằng **danh sách liên kết đơn (Singly Linked
List)**. Mỗi Node lưu mã khách hàng trong `value` và tham chiếu đến Node
tiếp theo trong `next`. Lớp `PreorderList` quản lý hai tham chiếu:

-   `head`: Node đầu tiên của danh sách.
-   `tail`: Node cuối cùng của danh sách.

Chương trình cung cấp các chức năng xem danh sách, xem một trang gồm tối
đa 3 khách, thêm khách vào cuối, chèn khách ưu tiên vào vị trí chỉ định,
hủy suất theo vị trí và thoát.

## 2. Phân tích Input/Output

### 2.1. Các phương thức của lớp `PreorderList`

  -------------------------------------------------------------------------------------------
  Phương thức                 Input                   Output / kết quả
  --------------------------- ----------------------- ---------------------------------------
  `count()`                   Không có tham số ngoài  Trả về số Node hiện có trong danh sách.
                              `self`                  Danh sách rỗng trả về `0`.

  `add_last(value)`           `value`: mã khách hàng  Thêm một Node vào cuối danh sách. Không
                              cần thêm                cần trả về giá trị.

  `get(index)`                `index`: chỉ số bắt đầu Trả về `value` tại chỉ số đó. Nếu chỉ
                              từ `0`                  số ngoài `0..count()-1`, báo
                                                      `IndexError("Chỉ số ngoài phạm vi")`.

  `insert_at(index, value)`   `index`: chỉ số chèn từ Chèn Node vào vị trí chỉ định. Nếu chỉ
                              `0` đến `count()`;      số không hợp lệ, báo
                              `value`: mã khách       `IndexError("Chỉ số ngoài phạm vi")`.

  `remove_at(index)`          `index`: chỉ số cần     Xóa Node tại vị trí đó và trả về mã
                              xóa, từ `0` đến         khách (`removed.value`). Nếu chỉ số
                              `count()-1`             không hợp lệ, báo
                                                      `IndexError("Chỉ số ngoài phạm vi")`.

  `to_text()`                 Không có tham số ngoài  Trả về chuỗi biểu diễn danh sách, kết
                              `self`                  thúc bằng `None`.
  -------------------------------------------------------------------------------------------

### 2.2. Các hàm xử lý nghiệp vụ

  ------------------------------------------------------------------------------------------------------------------------------
  Hàm                                            Input                   Output / kết quả
  ---------------------------------------------- ----------------------- -------------------------------------------------------
  `check_code(customers, text)`                  Danh sách và mã khách   Chuẩn hóa mã bằng cách bỏ khoảng trắng hai đầu, chuyển
                                                 do người dùng nhập      thành chữ hoa; trả về mã hợp lệ. Mã sai định dạng báo
                                                                         `ValueError("Mã khách phải có dạng KH và 3 chữ số")`.
                                                                         Mã trùng báo
                                                                         `ValueError("Khách <mã> đã có trong danh sách")`.

  `parse_position(text, largest)`                Chuỗi vị trí và giới    Chuyển chuỗi thành số nguyên và kiểm tra phạm vi từ `1`
                                                 hạn lớn nhất            đến `largest`. Không phải số nguyên báo
                                                                         `ValueError("Vị trí phải là số nguyên")`; ngoài phạm vi
                                                                         báo `ValueError("Vị trí phải từ 1 đến <largest>")`.

  `deposit(customers, text)`                     Danh sách và mã khách   Thêm khách vào cuối; trả về tuple
                                                 mới                     `(mã khách, vị trí mới)`.

  `prioritize(customers, text, position_text)`   Danh sách, mã khách và  Kiểm tra mã trước, sau đó kiểm tra vị trí từ `1` đến
                                                 vị trí muốn chèn        `count()+1`; chèn khách và trả về `(mã khách, vị trí)`.

  `cancel_at(customers, position_text)`          Danh sách và vị trí cần Nếu danh sách rỗng báo
                                                 hủy                     `ValueError("Danh sách đặt cọc đang trống")`. Nếu hợp
                                                                         lệ, xóa khách và trả về
                                                                         `(mã khách đã xóa, vị trí ban đầu)`.

  `page(customers, start_text)`                  Danh sách và vị trí bắt Trả về danh sách phụ gồm tối đa 3 tuple
                                                 đầu xem                 `(vị trí, mã khách)`. Nếu bắt đầu ở gần cuối danh sách
                                                                         thì chỉ trả về các khách còn lại.
  ------------------------------------------------------------------------------------------------------------------------------

### 2.3. Input và Output của chương trình

**Input:**

-   Lựa chọn chức năng từ menu `1` đến `5`.
-   Lựa chọn xem toàn bộ hoặc xem một trang.
-   Mã khách hàng cần thêm hoặc chèn.
-   Vị trí cần xem, chèn hoặc hủy.

**Output:**

-   Danh sách khách hàng và tổng số khách.
-   Các khách trong trang được yêu cầu, mỗi khách hiển thị kèm vị trí.
-   Thông báo thêm khách, chèn khách hoặc hủy suất thành công.
-   Thông báo lỗi tương ứng khi dữ liệu không hợp lệ.
-   Thông báo kết thúc chương trình.

## 3. Phân tích các cách giải quyết

### 3.1. Cách 1 -- Dùng Python List

Có thể lưu các mã khách hàng trong một Python List.

-   Truy cập phần tử theo chỉ số nhanh, trung bình `O(1)`.
-   Thêm cuối thường có độ phức tạp trung bình `O(1)`.
-   Chèn hoặc xóa ở đầu/giữa phải dịch chuyển các phần tử phía sau, có
    độ phức tạp `O(n)`.

Cách này dễ viết và dễ truy cập theo vị trí. Tuy nhiên, bài yêu cầu
luyện tập danh sách liên kết đơn và không dùng Python List để lưu danh
sách khách hàng, nên không chọn cách này.

### 3.2. Cách 2 -- Dùng danh sách liên kết đơn

Mỗi khách hàng được lưu trong một Node. Node hiện tại trỏ đến Node kế
tiếp thông qua thuộc tính `next`.

Ví dụ:

``` text
head
 |
 v
KH101 -> KH102 -> KH103 -> None
                   ^
                   |
                  tail
```

Ưu điểm:

-   Có thể thêm hoặc xóa Node bằng cách thay đổi liên kết `next`, không
    phải dịch chuyển các phần tử như Python List.
-   Có thể cập nhật `head` và `tail` khi thêm hoặc xóa ở hai đầu.
-   Phù hợp mục tiêu thực hành Node, con trỏ liên kết và duyệt danh
    sách.

Nhược điểm:

-   Muốn truy cập một vị trí bất kỳ phải đi từ `head` qua các Node trước
    đó.
-   Cần xử lý cẩn thận các trường hợp danh sách rỗng, chỉ có một Node,
    thêm/xóa ở đầu hoặc cuối.

**Lựa chọn:** Sử dụng danh sách liên kết đơn vì phù hợp yêu cầu bài tập
và giúp thực hành thao tác liên kết giữa các Node.

## 4. Thiết kế thuật toán và độ phức tạp

Gọi `n` là số Node trong danh sách.

  ------------------------------------------------------------------------------
  Phương thức                 Ý tưởng xử lý                            Thời gian
  --------------------------- --------------------- ----------------------------
  `count()`                   Duyệt từ `head` đến                         `O(n)`
                              `None`, tăng biến đếm 
                              sau mỗi Node.         

  `add_last(value)`           Tạo Node mới. Nếu                           `O(1)`
                              rỗng thì `head` và    
                              `tail` cùng trỏ đến   
                              Node mới; nếu không   
                              thì nối `tail.next`   
                              rồi cập nhật `tail`.  

  `get(index)`                Đi từ `head`, di                            `O(n)`
                              chuyển qua `index`    
                              liên kết rồi lấy      
                              `value`.              

  `insert_at(index, value)`   Nếu chèn đầu thì cập                        `O(n)`
                              nhật `head`; nếu chèn 
                              cuối thì nối từ       
                              `tail` và cập nhật    
                              `tail`; nếu ở giữa    
                              thì tìm Node đứng     
                              trước rồi nối Node    
                              mới vào.              

  `remove_at(index)`          Nếu xóa đầu thì                             `O(n)`
                              chuyển `head`; nếu    
                              xóa giữa/cuối thì tìm 
                              Node đứng trước, bỏ   
                              qua Node cần xóa bằng 
                              cách nối lại `next`;  
                              nếu xóa cuối thì cập  
                              nhật `tail`.          

  `to_text()`                 Duyệt toàn bộ Node và                       `O(n)`
                              ghép mã khách thành   
                              chuỗi.                

  `check_code()`              Kiểm tra định dạng                          `O(n)`
                              rồi duyệt danh sách   
                              để tìm mã trùng.      

  `page()`                    Lấy tối đa 3 khách;      `O(n)` với số phần tử mỗi
                              mỗi lần gọi `get()`             trang cố định là 3
                              có thể phải duyệt     
                              danh sách.            
  ------------------------------------------------------------------------------

### 4.1. Vì sao `insert_at()` và `remove_at()` cần xử lý riêng đầu/cuối?

Khi chèn ở đầu, cần cập nhật `head` để Node mới trở thành Node đầu tiên.
Khi chèn cuối, cần nối Node cuối cũ với Node mới rồi cập nhật `tail`.

Khi xóa đầu, cần chuyển `head` sang Node tiếp theo. Khi xóa cuối, cần
cập nhật `tail` về Node đứng trước Node bị xóa. Nếu danh sách trở thành
rỗng thì cả `head` và `tail` phải bằng `None`.

Đối với vị trí ở giữa, chỉ cần tìm Node đứng trước rồi thay đổi liên
kết. Ví dụ xóa `C` trong `A -> B -> C -> D`, thực hiện `B.next = D` để
bỏ qua Node `C`.

## 5. Các trường hợp biên và cách xử lý

  -----------------------------------------------------------------------
  Trường hợp                          Cách xử lý
  ----------------------------------- -----------------------------------
  Danh sách ban đầu rỗng              Khi thêm Node đầu tiên, gán cả
                                      `head` và `tail` bằng Node mới.

  Chèn vào vị trí đầu                 Node mới trỏ đến `head` cũ, sau đó
                                      cập nhật `head`.

  Chèn vào cuối                       Nối `tail.next` với Node mới rồi
                                      cập nhật `tail`.

  Chèn vào giữa                       Tìm Node đứng trước vị trí chèn và
                                      nối lại hai liên kết.

  Xóa Node đầu tiên                   Lưu Node bị xóa, chuyển `head` sang
                                      Node tiếp theo.

  Xóa Node cuối cùng                  Chuyển `tail` về Node đứng trước;
                                      nếu danh sách rỗng thì đặt cả
                                      `head` và `tail` bằng `None`.

  Xóa Node duy nhất                   Sau khi xóa, `head` và `tail` đều
                                      bằng `None`.

  Mã khách viết chữ thường hoặc có    Dùng `strip()` và `upper()` để
  khoảng trắng hai đầu                chuẩn hóa trước khi kiểm tra.

  Mã khách sai định dạng              Chỉ chấp nhận mã gồm `KH` và đúng 3
                                      chữ số.

  Mã khách đã tồn tại                 Duyệt danh sách để phát hiện trùng
                                      và báo lỗi.

  Vị trí nhập không phải số nguyên    Báo lỗi `Vị trí phải là số nguyên`.

  Vị trí nhỏ hơn hoặc lớn hơn phạm vi Kiểm tra phạm vi trước khi thao tác
                                      và báo lỗi tương ứng.

  Xem trang ở gần cuối danh sách      Chỉ hiển thị các Node còn lại,
                                      không truy cập vượt quá cuối danh
                                      sách.

  Hủy khi danh sách rỗng              Báo `Danh sách đặt cọc đang trống`.
  -----------------------------------------------------------------------

## 6. Quy ước vị trí

Chương trình cần phân biệt hai cách đánh số:

-   Vị trí hiển thị cho người dùng bắt đầu từ `1`.
-   Chỉ số `index` dùng bên trong danh sách liên kết bắt đầu từ `0`.

Vì vậy, khi người dùng nhập vị trí `position`, chương trình chuyển sang
chỉ số bằng `position - 1` trước khi gọi `get()`, `insert_at()` hoặc
`remove_at()`.

Ví dụ: khách ở vị trí thứ `3` theo cách đếm của người dùng có chỉ số `2`
trong danh sách liên kết.

## 7. Kiểm thử

Các nhóm kiểm thử cần thực hiện:

1.  **Kiểm thử phương thức danh sách:** kiểm tra `count`, `add_last`,
    `get`, `insert_at`, `remove_at` với danh sách rỗng, một Node, nhiều
    Node và chỉ số không hợp lệ.
2.  **Kiểm thử nghiệp vụ:** kiểm tra mã đúng, mã sai định dạng, mã
    trùng, vị trí hợp lệ, vị trí không hợp lệ, thêm khách, chèn khách và
    hủy khách.
3.  **Kiểm thử phân trang:** xem từ vị trí đầu, giữa và gần cuối danh
    sách; bảo đảm mỗi trang không vượt quá 3 khách.
4.  **Kiểm thử chương trình:** nhập lần lượt các lựa chọn menu, dữ liệu
    hợp lệ và dữ liệu không hợp lệ để kiểm tra thông báo.

Lệnh kiểm tra:

``` bash
python kiem_tra.py
```

Chỉ kết luận bài đạt yêu cầu sau khi chạy kiểm tra trên máy và xác nhận
các nhóm kiểm thử đều thành công. Không tự ghi kết quả kiểm thử hoặc số
liệu thời gian khi chưa thực sự chạy.

## 8. Kết luận

Bài tập sử dụng danh sách liên kết đơn để quản lý khách đặt cọc trước.
Các thao tác thêm, chèn, truy cập và xóa được thực hiện bằng cách duyệt
Node và cập nhật liên kết `next`. Hai tham chiếu `head` và `tail` giúp
quản lý đầu và cuối danh sách thuận tiện hơn.

Qua bài tập, có thể hiểu rõ cách một Node liên kết với Node tiếp theo,
cách cập nhật `head`/`tail`, cách xử lý danh sách rỗng và sự khác nhau
giữa vị trí người dùng nhập (bắt đầu từ 1) với chỉ số trong cấu trúc dữ
liệu (bắt đầu từ 0).
