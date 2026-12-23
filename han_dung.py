"""cac ham xu ly lo thuoc theo han dung"""

def make_lots():
    """tao du lieu mau"""
    return [
        ["L01", "Paracetamol 500mg", "2027-03-15"],
        ["L02", "Vitamin C", "2026-11-30"],
        ["L03", "Oresol", "2027-01-10"],
        ["L04", "Siro ho", "2026-08-05"],
    ]


def check_date(text):
    """kiem tra ngay va tra ve chuoi ngay"""
    message = "Ngày phải có dạng YYYY-MM-DD hợp lệ"
    if not isinstance(text, str):
        raise ValueError(message)
    date_text = text.strip()
    if len(date_text) != 10 or date_text[4] != "-" or date_text[7] != "-":
        raise ValueError(message)
    year_text = date_text[0:4]
    month_text = date_text[5:7]
    day_text = date_text[8:10]
    if not (all("0" <= c <= "9" for c in year_text)
            and all("0" <= c <= "9" for c in month_text)
            and all("0" <= c <= "9" for c in day_text)):
        raise ValueError(message)
    year = int(year_text)
    month = int(month_text)
    day = int(day_text)
    if year < 2020 or year > 2040 or month < 1 or month > 12 or day < 1 or day > 31:
        raise ValueError(message)
    return date_text


def add_lot(lots, code, drug, date_text):
    """kiem tra va them lo moi"""
    code = str(code).strip().upper()
    drug = str(drug).strip()
    if code == "":
        raise ValueError("Mã lô không được để trống")
    for lot in lots:
        if str(lot[0]).strip().upper() == code:
            raise ValueError("Mã lô đã có: " + code)
    if drug == "":
        raise ValueError("Tên thuốc không được để trống")
    date_text = check_date(date_text)
    lots.append([code, drug, date_text])
    return code


def sort_by_expiry(lots):
    """sap xep bang insertion sort tren ban sao"""
    result = [lot[:] for lot in lots]
    for i in range(1, len(result)):
        current_lot = result[i]
        j = i - 1
        while j >= 0 and (result[j][2], result[j][0]) > (current_lot[2], current_lot[0]):
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current_lot
    return result


def next_to_sell(lots):
    """lay lo co han dung som nhat ra kho"""
    if len(lots) == 0:
        raise ValueError("Kho trống")
    first_lot = sort_by_expiry(lots)[0]
    for i in range(len(lots)):
        if lots[i][0] == first_lot[0]:
            return lots.pop(i)


def expired(lots, today_text):
    """lay cac lo co han dung truoc ngay kiem tra"""
    today = check_date(today_text)
    result = []
    for lot in sort_by_expiry(lots):
        if lot[2] < today:
            result.append(lot)
    return result
