"""Phần 1 (AI-0): lịch sạc trong ngày có Hoàn tác và Làm lại."""

from ctdl import LinkedStack


class LichSac:
    def __init__(self):
        self.ds_lich = []  # biển số theo thứ tự lượt sạc
        self._lich_su = LinkedStack()  # thao tác đã làm, gần nhất ở đỉnh
        self._lam_lai = LinkedStack()  # thao tác vừa hoàn tác, chờ làm lại


def dat_lich(self, bien_so):
    """Thêm bien_so vào cuối danh sách, ghi lịch sử.
    Đã có thì báo lỗi, không ghi gì."""
    if bien_so in self.ds_lich:
        raise ValueError("Xe đã có lịch sạc")
    self.ds_lich.append(bien_so)
    self._lich_su.push(("dat", bien_so))
    self._lam_lai.clear()


def huy_lich(self, bien_so):
    """Bỏ bien_so khỏi danh sách, ghi vị trí, trả True.
    Không có thì trả False."""
    if bien_so not in self.ds_lich:
        return False

    vi_tri = self.ds_lich.index(bien_so)
    del self.ds_lich[vi_tri]
    self._lich_su.push(("huy", bien_so, vi_tri))
    self._lam_lai.clear()
    return True


def hoan_tac(self):
    """Bỏ thao tác gần nhất và đưa danh sách về trạng thái trước đó."""
    if self._lich_su.is_empty():
        return None
    thao_tac = self._lich_su.pop()
    loai = thao_tac[0]
    bien_so = thao_tac[1]
    if loai == "dat":
        self.ds_lich.remove(bien_so)
    elif loai == "huy":
        vi_tri = thao_tac[2]
        self.ds_lich.insert(vi_tri, bien_so)
    self._lam_lai.push(thao_tac)
    return bien_so


def lam_lai(self):
    """Thực hiện lại thao tác vừa hoàn tác."""
    if self._lam_lai.is_empty():
        return None

    thao_tac = self._lam_lai.pop()

    loai = thao_tac[0]
    bien_so = thao_tac[1]

    if loai == "dat":
        self.ds_lich.append(bien_so)

    elif loai == "huy":
        self.ds_lich.remove(bien_so)

    self._lich_su.push(thao_tac)

    return bien_so
