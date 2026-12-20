class ListNode:
    def __init__(self, val: int = 0, next: ListNode | None = None) -> None:
        self.val = val
        self.next = next


def assert_result(received: ListNode | None, expected: list[int]) -> None:
    actual = linked_list_to_list(received)

    assert actual == expected, f'\nExpected: {expected}\nReceived: {actual}'


def list_to_linked_list(values: list[int]) -> ListNode | None:
    """Convert a Python list into a singly linked list."""

    dummy = ListNode()
    curr = dummy

    for value in values:
        curr.next = ListNode(value)
        curr = curr.next

    return dummy.next


def linked_list_to_list(head: ListNode | None) -> list[int]:
    """Convert a singly linked list into a Python list."""

    result: list[int] = []

    while head:
        result.append(head.val)
        head = head.next

    return result
