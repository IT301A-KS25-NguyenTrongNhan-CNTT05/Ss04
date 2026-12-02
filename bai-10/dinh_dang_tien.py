"""Định dạng số tiền và tạo dòng biên lai chuyển tiền trên ví MoMo."""


def format_money(amount):
    """Định dạng số nguyên amount thành chuỗi có dấu chấm ngăn cách hàng nghìn."""
    # Xử lý số âm trước khi đệ quy để các bước sau chỉ làm việc với số không âm
    if amount < 0:
        return "-" + format_money(-amount)

    # Trường hợp cơ sở: số có ít hơn 4 chữ số thì giữ nguyên
    if amount < 1000:
        return str(amount)

    # Phần ghép: định dạng phần đầu và nối với nhóm 3 chữ số cuối (luôn đủ 3 ký tự)
    head = format_money(amount // 1000)
    remainder = amount % 1000
    if remainder < 10:
        tail = "00" + str(remainder)
    elif remainder < 100:
        tail = "0" + str(remainder)
    else:
        tail = str(remainder)

    return head + "." + tail


def receipt_line(name, amount):
    """Tạo dòng biên lai chuyển tiền với tên người nhận đã chuẩn hóa khoảng trắng."""
    words = name.split()
    clean_name = " ".join(words) if words else "Không rõ người nhận"
    formatted_amount = format_money(amount)
    return f"Chuyển tiền cho {clean_name}: {formatted_amount}đ"


if __name__ == "__main__":
    for val in (0, 950, 1000, 1005, 45000, 1234567, 1000005, 2500000000, -1500000):
        print(format_money(val))
    print(receipt_line("  Nguyễn   Văn  An  ", 1005000))
    print(receipt_line("   ", 20000))