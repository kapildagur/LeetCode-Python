from leetcode_python.utils.linked_list import ListNode, list_to_linked_list


class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> ListNode | None:

        p1 = headA
        p2 = headB

        while p1 is not p2:
            p1 = p1.next if p1 else headB
            p2 = p2.next if p2 else headA

        return p1


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    values_a = [4, 1]
    values_b = [5, 6, 1]
    values_ab = [8, 4, 5]

    headA = list_to_linked_list(values_a)
    headB = list_to_linked_list(values_b)
    headAB = list_to_linked_list(values_ab)

    # Binding common in both heads
    headA.next.next = headAB
    headB.next.next.next = headAB

    exp = headAB

    res = sol.getIntersectionNode(headA, headB)

    assert res is exp, (values_a, values_b, values_ab, exp, res)

    # Test 2
    values_a = [1, 9, 1]
    values_b = [1]
    values_ab = [2, 4]

    headA = list_to_linked_list(values_a)
    headB = list_to_linked_list(values_b)
    headAB = list_to_linked_list(values_ab)

    # Binding common in both heads
    headA.next.next.next = headAB
    headB.next = headAB

    exp = headAB

    res = sol.getIntersectionNode(headA, headB)

    assert res is exp, (values_a, values_b, values_ab, exp, res)

    # Test 3
    values_a = [2, 6, 4]
    values_b = [1, 5]

    headA = list_to_linked_list(values_a)
    headB = list_to_linked_list(values_b)

    exp = None

    res = sol.getIntersectionNode(headA, headB)

    assert res is exp, (values_a, values_b, values_ab, exp, res)
