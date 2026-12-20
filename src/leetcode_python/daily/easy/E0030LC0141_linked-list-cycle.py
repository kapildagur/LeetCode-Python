from leetcode_python.utils.linked_list import ListNode, list_to_linked_list


class Solution:
    def hasCycle(self, head: ListNode | None) -> bool:
        slow = fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow is fast:
                return True

        return False


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    values = [3, 2, 0, -4]
    head = list_to_linked_list(values)

    # Cycle formed
    head.next.next.next = head.next

    exp = True

    res = sol.hasCycle(head)

    assert res is exp, (values, exp, res)

    # Test 2
    values = [1, 2]
    head = list_to_linked_list(values)

    # Cycle formed
    head.next.next = head

    exp = True

    res = sol.hasCycle(head)

    assert res is exp, (values, exp, res)

    # Test 3
    values = [1]
    head = list_to_linked_list(values)

    exp = False

    res = sol.hasCycle(head)

    assert res is exp, (values, exp, res)
