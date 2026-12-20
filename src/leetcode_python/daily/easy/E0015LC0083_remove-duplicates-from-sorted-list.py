from leetcode_python.utils.linked_list import (
    ListNode,
    assert_result,
    list_to_linked_list,
)


class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        curr = head

        while curr and curr.next:
            if curr.val == curr.next.val:
                curr.next = curr.next.next
            else:
                curr = curr.next

        return head


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    values = [1, 1, 2]
    head = list_to_linked_list(values)

    exp = [1, 2]

    res = sol.deleteDuplicates(head)

    assert_result(res, exp)

    # Test 2
    values = [1, 1, 2, 3]
    head = list_to_linked_list(values)

    exp = [1, 2, 3]

    res = sol.deleteDuplicates(head)

    assert_result(res, exp)
