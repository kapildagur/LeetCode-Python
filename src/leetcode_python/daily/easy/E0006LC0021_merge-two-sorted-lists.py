from __future__ import annotations

from leetcode_python.utils.linked_list import (
    ListNode,
    assert_result,
    list_to_linked_list,
)


class Solution:
    def mergeTwoLists(
        self, list1: ListNode | None, list2: ListNode | None
    ) -> ListNode | None:

        # Base condition
        if not list1 or not list2:
            return list1 or list2

        # Determine the initial head
        if list1.val <= list2.val:
            head = list1
            list1 = list1.next
        else:
            head = list2
            list2 = list2.next

        curr = head

        # Merge both sorted linked lists
        while list1 and list2:
            if list1.val <= list2.val:
                curr.next = list1
                list1 = list1.next
            else:
                curr.next = list2
                list2 = list2.next

            curr = curr.next

        # Attach remaining nodes
        curr.next = list1 or list2

        return head


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    list1 = list_to_linked_list([1, 2, 4])
    list2 = list_to_linked_list([1, 3, 4])

    exp = [1, 1, 2, 3, 4, 4]

    res = sol.mergeTwoLists(list1, list2)

    assert_result(res, exp)

    # Test 2
    list1 = None
    list2 = list_to_linked_list([0])

    res = sol.mergeTwoLists(list1, list2)

    exp = [0]

    assert_result(res, exp)

    # Test 3
    list1 = None
    list2 = None
    res = sol.mergeTwoLists(list1, list2)

    exp: list[int] = []

    assert_result(res, exp)

    # Test 4
    list1 = list_to_linked_list([1, 5, 7])
    list2 = list_to_linked_list([2, 3, 4, 6, 8, 9])

    res = sol.mergeTwoLists(list1, list2)

    exp = [1, 2, 3, 4, 5, 6, 7, 8, 9]

    assert_result(res, exp)
