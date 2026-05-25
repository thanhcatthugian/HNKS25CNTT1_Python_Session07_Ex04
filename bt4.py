while True:
    sign_string = input("Nhập vào một chuỗi đăng ký: ")
    if len(sign_string.strip())==0:
        print("Số lượng phiếu đăng ký không hợp lệ")
        break;
    elif len(sign_string.split("|")) < 4:
        print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
        continue
    else:
        part = sign_string.split("|")
        name = part[0].strip().title()
        course = part[1].strip().title()
        stu_id = part[2].strip().upper()
        email = part[3].strip().lower()
        verify_code = stu_id + "_"+course.upper()
        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue
        elif len(stu_id)<5: 
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue
        else:
            print("===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====\n"
                  f"Học viên: {name}\n"
                  f"Khóa học: {course}\n"
                  f"Mã học viên: {stu_id}\n"
                  f"Email: {email}\n"
                  f"Mã xác nhận: {verify_code}"
                  )
'''
Cách giải quyết các vấn đề đang có:
    Họ tên bị thừa khoảng trắng và viết hoa lộn xộn.
        Sử dụng strip để xóa khoảng trắng hai đầu kết hợp với title để tự động viết hoa sau cách 
    Tên khóa học chưa được chuẩn hóa.
        Sử dụng strip để xóa khoảng trắng hai đầu kết hợp với title để tự động viết hoa sau cách 
    Mã học viên chưa viết hoa đồng nhất.
        Sử dụng strip để xóa khoảng trắng hai đầu kết hợp với upper để viết hoa tất cả nội dung
    Email có chữ hoa, không đúng định dạng chuẩn lưu trữ.
        Sử dụng strip để xóa khoảng trắng hai đầu kết hợp với lower để viết thường tất cả nội dung
    Toàn bộ thông tin đang nằm trong một chuỗi duy nhất, cần tách ra để xử lý.
        Sử dụng split để tách chuõi ban đầu thành các thông tin nhỏ hơn trước khi bắt đầu xử lý các thông tin
    Nếu số lượng phiếu đăng ký nhỏ hơn hoặc bằng 0
        Sử dụng len cho biến chứa chuỗi ban đầu nhập vào nếu <=0 thì báo lỗi
    Nếu chuỗi đăng ký sau khi tách bằng dấu | không đủ 4 phần
        Tại biến lưu các giá trị sau khi đã được tách chuỗi tiếp tục sử dụng len nếu < 4 thì báo lỗi
    Nếu email sau khi chuẩn hóa không chứa ký tự @
        Tại vị trí của dữ liệu email dùng not in/in để kiểm tra liệu "@" có chứa trong email hay không
    Nếu mã học viên sau khi chuẩn hóa có độ dài nhỏ hơn 5 ký tự
        Sử dụng len cho biến lưu trữ giá trị mã học viên được nhập vào nếu <5 thì báo lỗi
'''