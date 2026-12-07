"""Chỉnh sửa thứ tự danh sách phát bằng danh sách liên kết đơn."""

class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class EditablePlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def find(self, code):
        current = self.head
        while current is not None:
            if current.value.partition(' - ')[0] == code:
                return current
            current = current.next
        return None

    def add_song(self, code, title):
        code, title = code.strip().upper(), title.strip()
        if self.find(code) is not None:
            return f'Bài {code} đã có trong danh sách phát.'
        node = Node(f'{code} - {title}')
        if self.head is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self.size += 1
        return f'Đã thêm: {node.value}'

    def insert_after(self, after_code, code, title):
        after_code, code, title = after_code.strip().upper(), code.strip().upper(), title.strip()
        if self.find(code) is not None:
            return f'Bài {code} đã có trong danh sách phát.'
        after_node = self.find(after_code)
        if after_node is None:
            return f'Không tìm thấy bài {after_code} để chèn sau.'
        node = Node(f'{code} - {title}')
        # Giữ phần sau trước khi thay liên kết của node mốc.
        node.next = after_node.next
        after_node.next = node
        if after_node is self.tail:
            self.tail = node
        self.size += 1
        return f'Đã chèn: {node.value} (sau {after_code})'

    def move_to_top(self, code):
        code = code.strip().upper()
        previous, current = None, self.head
        while current is not None and current.value.partition(' - ')[0] != code:
            previous, current = current, current.next
        if current is None:
            return f'Không tìm thấy bài {code} trong danh sách phát.'
        if current is self.head:
            return f'Bài {code} đã ở đầu danh sách phát.'
        # Gỡ node và cập nhật tail nếu cần.
        previous.next = current.next
        if current is self.tail:
            self.tail = previous
        # Nối chính node cũ vào đầu.
        current.next = self.head
        self.head = current
        return f'Đã đưa lên đầu: {current.value}'

    def to_lines(self):
        if self.head is None:
            return ['Danh sách phát đang trống.']
        result, current, index = [], self.head, 1
        while current is not None:
            result.append(f'{index}. {current.value}')
            current = current.next
            index += 1
        return result


if __name__ == '__main__':
    playlist = EditablePlaylist()
    print(playlist.add_song('ZM001', 'Bình minh trên phố'))
    print(playlist.add_song('  zm002 ', ' Mưa đêm '))
    print(playlist.add_song('ZM003', 'Đường về nhà'))
    print(playlist.insert_after('zm001', 'ZM004', 'Phố cũ'))
    print(playlist.insert_after('ZM999', 'ZM005', 'Gió qua thềm'))
    print(playlist.insert_after('ZM002', 'zm004', 'Phố cũ'))
    print(playlist.insert_after('ZM003', 'ZM005', 'Gió qua thềm'))
    print(playlist.add_song('ZM006', 'Ngày nắng'))
    for line in playlist.to_lines():
        print(line)
    print(playlist.move_to_top('ZM001'))
    print(playlist.move_to_top('ZM999'))
    print(playlist.move_to_top('zm006'))
    print(playlist.add_song('ZM007', 'Đêm thành phố'))
    for line in playlist.to_lines():
        print(line)
    print('Số bài:', playlist.size, '| bài cuối:', playlist.tail.value)
