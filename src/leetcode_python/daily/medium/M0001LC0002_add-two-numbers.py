from leetcode_python.utils.linked_list import (
    ListNode,
    linked_list_to_list,
    list_to_linked_list,
)


class Solution:
    def addTwoNumbers(
        self, l1: ListNode | None, l2: ListNode | None
    ) -> ListNode | None:

        result = ListNode(0)
        current = result
        carry = 0

        while l1 or l2 or carry:
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0

            total = val1 + val2 + carry
            carry, digit = divmod(total, 10)

            current.next = ListNode(digit)
            current = current.next

            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

        return result.next


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    values_l1 = [2, 4, 3]
    values_l2 = [5, 6, 4]

    l1 = list_to_linked_list(values_l1)
    l2 = list_to_linked_list(values_l2)

    exp = [7, 0, 8]

    res = linked_list_to_list(sol.addTwoNumbers(l1, l2))

    assert res == exp, (values_l1, values_l2, exp, res)

    # Test 2
    values_l1 = [0]
    values_l2 = [0]

    l1 = list_to_linked_list(values_l1)
    l2 = list_to_linked_list(values_l2)

    exp = [0]

    res = linked_list_to_list(sol.addTwoNumbers(l1, l2))

    assert res == exp, (values_l1, values_l2, exp, res)

    # Test 3
    values_l1 = [9, 9, 9, 9, 9, 9, 9]
    values_l2 = [9, 9, 9, 9]

    l1 = list_to_linked_list(values_l1)
    l2 = list_to_linked_list(values_l2)

    exp = [8, 9, 9, 9, 0, 0, 0, 1]

    res = linked_list_to_list(sol.addTwoNumbers(l1, l2))

    assert res == exp, (values_l1, values_l2, exp, res)
