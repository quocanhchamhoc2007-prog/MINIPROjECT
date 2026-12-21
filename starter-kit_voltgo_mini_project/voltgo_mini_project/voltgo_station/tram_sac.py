"""Phần 2 (AI-1): điều phối hai hàng chờ (ưu tiên, thường) của một trạm sạc."""

from collections import deque
from ctdl import LinkedQueue

NGUONG_UU_TIEN = 20  # pin dưới mức này (%) vào hàng ưu tiên
TOI_DA_UU_TIEN_LIEN_TIEP = 3  # sau 3 xe ưu tiên liên tiếp phải gọi 1 xe thường (nếu có)
SO_XE_GAN_DAY = 5


def chuan_hoa_bien_so(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, viết hoa. Hợp lệ khi có dạng 2 chữ số, 1 chữ cái, dấu -,
    3 chữ số, dấu ., 2 chữ số (ví dụ 51K-123.45). Sai báo ValueError("Biển số không hợp lệ").
    """
    bs = text.strip().upper()
    ok = (
        len(bs) == 10
        and bs[:2].isdigit()
        and bs[2].isalpha()
        and bs[2].isascii()
        and bs[3] == "-"
        and bs[4:7].isdigit()
        and bs[7] == "."
        and bs[8:].isdigit()
    )
    if not ok:
        raise ValueError("Biển số không hợp lệ")
    return bs


class TramSac:
    def __init__(self):
        self.hang_uu_tien = LinkedQueue()
        self.hang_thuong = LinkedQueue()
        self._lien_tiep = 0  # số xe ưu tiên vừa gọi liên tiếp
        self.gan_day = deque(maxlen=SO_XE_GAN_DAY)  # các xe vừa gọi, mới nhất ở cuối

    def xe_den(self, bien_so_text, pin_text):
        """Xếp xe vào hàng ưu tiên hoặc hàng thường."""

        # Bước 1: Chuẩn hóa biển số
        bien_so = chuan_hoa_bien_so(bien_so_text)

        # Bước 2: Kiểm tra pin
        try:
            pin = int(pin_text)
        except (ValueError, TypeError):
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")

        if not 0 <= pin <= 100:
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")

        # Bước 3: Kiểm tra xe đã có trong hàng chờ chưa
        if (
            bien_so in self.hang_uu_tien.to_list()
            or bien_so in self.hang_thuong.to_list()
        ):
            raise ValueError("Xe đã có trong hàng chờ")

        # Bước 4: Xếp xe vào hàng phù hợp
        if pin < NGUONG_UU_TIEN:
            self.hang_uu_tien.enqueue(bien_so)
            return ("uu_tien", bien_so)
        else:
            self.hang_thuong.enqueue(bien_so)
            return ("thuong", bien_so)

    def goi_xe(self):
        """Gọi xe tiếp theo vào trụ sạc."""

        # Bước 1: Kiểm tra cả hai hàng đều rỗng
        if self.hang_uu_tien.is_empty() and self.hang_thuong.is_empty():
            return None

        # Bước 2: Xác định có phải gọi xe thường không
        if (
            not self.hang_thuong.is_empty()
            and self._lien_tiep >= TOI_DA_UU_TIEN_LIEN_TIEP
        ):

            bien_so = self.hang_thuong.dequeue()
            self._lien_tiep = 0

        # Bước 3: Nếu còn xe ưu tiên thì gọi xe ưu tiên
        elif not self.hang_uu_tien.is_empty():

            bien_so = self.hang_uu_tien.dequeue()
            self._lien_tiep += 1

        # Bước 4: Không còn xe ưu tiên thì gọi xe thường
        else:
            bien_so = self.hang_thuong.dequeue()
            self._lien_tiep = 0

        # Bước 5: Lưu xe vừa được gọi vào lịch sử gần đây
        self.gan_day.append(bien_so)

        return bien_so

    def roi_hang(self, bien_so_text):
        """Xe rời hàng chờ."""

        # Bước 1: Chuẩn hóa biển số
        bien_so = chuan_hoa_bien_so(bien_so_text)

        # Bước 2: Tìm và xóa ở hàng ưu tiên trước
        if self.hang_uu_tien.roi_hang(bien_so):
            return True

        # Bước 3: Nếu không có, tìm ở hàng thường
        if self.hang_thuong.roi_hang(bien_so):
            return True

        # Bước 4: Không tìm thấy
        return False

    def so_xe_cho(self):
        """Trả về số xe ở hai hàng chờ."""

        return (self.hang_uu_tien.size(), self.hang_thuong.size())
