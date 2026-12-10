"""Các thao tác nghiệp vụ hàng chờ Viettel Post."""

EMPTY_MESSAGE = "danh sách rỗng, không có phần tử để lấy"


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class WaitingLine:
    """Danh sách liên kết đơn có head, tail; issued là số lượt đã cấp số."""
    def __init__(self):
        self.head = None
        self.tail = None
        self.issued = 0

    def to_text(self):
        """Có sẵn. Chuỗi dạng "VP001 -> VP002 -> None"."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def add_last(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
        else:
            self.tail.next = new_node
        self.tail = new_node

    def remove_first(self):
        if self.head is None:
            raise IndexError(EMPTY_MESSAGE)
        value = self.head.value
        self.head = self.head.next
        # Khi lấy node cuối, cập nhật cả tail.
        if self.head is None:
            self.tail = None
        return value

    def count(self):
        current = self.head
        total = 0
        while current is not None:
            total += 1
            current = current.next
        return total

    def find(self, value):
        current = self.head
        index = 0
        while current is not None:
            if current.value == value:
                return index
            current = current.next
            index += 1
        return None

    def remove(self, value):
        previous = None
        current = self.head
        while current is not None:
            if current.value == value:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                # Nếu xóa tail, node trước trở thành tail mới.
                if current is self.tail:
                    self.tail = previous
                return True
            previous = current
            current = current.next
        return False


def take_ticket(line):
    line.issued += 1
    code = f"VP{line.issued:03d}"
    line.add_last(code)
    return code


def make_line():
    """Có sẵn. Hàng chờ mẫu: đã cấp VP001 đến VP004."""
    line = WaitingLine()
    for _ in range(4):
        take_ticket(line)
    return line


def normalize(text):
    code = text.strip().upper()
    if len(code) != 5 or not code.startswith("VP") or not all("0" <= c <= "9" for c in code[2:]):
        raise ValueError("Số thứ tự phải có dạng VP và 3 chữ số")
    return code


def call_next(line):
    return line.remove_first()


def position(line, text):
    code = normalize(text)
    index = line.find(code)
    if index is None:
        raise ValueError(f"Không có số {code} trong hàng chờ")
    return index + 1


def leave(line, text):
    code = normalize(text)
    if not line.remove(code):
        raise ValueError(f"Không có số {code} trong hàng chờ")
    return code
