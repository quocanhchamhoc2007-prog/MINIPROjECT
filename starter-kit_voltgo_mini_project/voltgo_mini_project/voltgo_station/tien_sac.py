
"""Phần 2 (AI-1): tính tiền sạc theo bậc, bằng đệ quy."""

# Mỗi bậc: (số kWh của bậc, đơn giá đồng/kWh).
# Bậc cuối không giới hạn (None).
BANG_GIA = [(10, 3500), (20, 4000), (None, 4500)]


def tien_sac(kwh, bang_gia=BANG_GIA):
    """Tiền sạc kwh theo bảng giá bậc thang bằng đệ quy."""

    # Trường hợp cơ sở: không có điện năng cần tính.
    if kwh == 0:
        return 0

    # Không còn bậc giá để tính.
    if not bang_gia:
        raise ValueError("Bảng giá không hợp lệ")

    gioi_han, don_gia = bang_gia[0]

    # Bậc cuối không giới hạn.
    if gioi_han is None:
        return kwh * don_gia

    # Nếu kWh nằm trong bậc hiện tại.
    if kwh <= gioi_han:
        return kwh * don_gia

    # Tính hết bậc hiện tại rồi đệ quy phần còn lại.
    tien_bac_hien_tai = gioi_han * don_gia
    kwh_con_lai = kwh - gioi_han

    return tien_bac_hien_tai + tien_sac(kwh_con_lai, bang_gia[1:])


def dinh_dang_tien(so_tien):
    """137500 -> '137.500đ'."""
    return f"{so_tien:,}".replace(",", ".") + "đ"
