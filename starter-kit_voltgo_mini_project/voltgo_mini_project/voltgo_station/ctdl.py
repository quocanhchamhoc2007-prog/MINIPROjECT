
"""Phần 1 (AI-0): Thư viện cấu trúc dữ liệu tuyến tính của VoltGo Station.

LinkedQueue và LinkedStack sử dụng các Node liên kết đơn.
Không dùng list hoặc collections.deque để lưu dữ liệu bên trong.
"""


class Node:
    """Node lưu giá trị và liên kết đến node tiếp theo."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    """Hàng đợi liên kết đơn – FIFO (vào trước, ra trước)."""

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        """Kiểm tra hàng đợi có rỗng không, O(1)."""
        return self._size == 0

    def enqueue(self, value):
        """Thêm value vào cuối hàng, O(1)."""
        new_node = Node(value)

        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

        self._size += 1

    def dequeue(self):
        """Lấy và trả về giá trị ở đầu hàng, O(1)."""
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")

        value = self.head.value
        self.head = self.head.next
        self._size -= 1

        if self._size == 0:
            self.head = None
            self.tail = None

        return value

    def size(self):
        """Trả về số phần tử trong hàng, O(1)."""
        return self._size

    def roi_hang(self, value):
        """Bỏ node đầu tiên có giá trị value.

        Trả về True nếu xóa thành công, False nếu không tìm thấy.
        """
        if self.is_empty():
            return False

        current = self.head
        previous = None

        while current is not None:
            if current.value == value:

                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next

                if current == self.tail:
                    self.tail = previous

                self._size -= 1

                if self._size == 0:
                    self.head = None
                    self.tail = None

                return True

            previous = current
            current = current.next

        return False

    def to_list(self):
        """Chuyển các phần tử thành list để quan sát, O(n).

        Chỉ tạo list kết quả, không dùng list để lưu hàng đợi.
        """
        result = []
        current = self.head

        while current is not None:
            result.append(current.value)
            current = current.next

        return result


class LinkedStack:
    """Ngăn xếp liên kết đơn – LIFO (vào sau, ra trước)."""

    def __init__(self):
        self.head = None
        self._size = 0

    def is_empty(self):
        """Kiểm tra ngăn xếp có rỗng không, O(1)."""
        return self._size == 0

    def push(self, value):
        """Đặt value lên đỉnh ngăn xếp, O(1)."""
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node
        self._size += 1

    def pop(self):
        """Lấy và trả về giá trị ở đỉnh, O(1)."""
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")

        value = self.head.value
        self.head = self.head.next
        self._size -= 1

        return value

    def peek(self):
        """Trả về giá trị ở đỉnh nhưng không xóa, O(1)."""
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")

        return self.head.value

    def size(self):
        """Trả về số phần tử trong ngăn xếp, O(1)."""
        return self._size

    def clear(self):
        """Xóa toàn bộ ngăn xếp, O(1)."""
        self.head = None
        self._size = 0
