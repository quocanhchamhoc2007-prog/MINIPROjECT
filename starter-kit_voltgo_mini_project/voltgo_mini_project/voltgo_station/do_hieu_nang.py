"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""

import timeit
from collections import deque
from ctdl import LinkedQueue


def do_goi_het(cac_n):
    """Đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""
    ket_qua = []

    for n in cac_n:
        # Bước 1: Tạo sẵn dữ liệu, không tính vào thời gian đo
        ds = list(range(n))

        q_linked = LinkedQueue()
        for i in range(n):
            q_linked.enqueue(i)

        q_deque = deque(range(n))

        # Bước 2: Đo thời gian lấy hết phần tử
        ms_list = timeit.timeit(lambda: [ds.pop(0) for _ in range(n)], number=1) * 1000

        ms_linked = (
            timeit.timeit(lambda: [q_linked.dequeue() for _ in range(n)], number=1)
            * 1000
        )

        ms_deque = (
            timeit.timeit(lambda: [q_deque.popleft() for _ in range(n)], number=1)
            * 1000
        )

        # Bước 3: Làm tròn 1 chữ số thập phân
        ket_qua.append((n, round(ms_list, 1), round(ms_linked, 1), round(ms_deque, 1)))

    return ket_qua
