from leetcode_python.utils.binary_tree import TreeNode, list_to_tree, tree_to_list


# NAIVE APPROCH(Non-recursive DFS; Stack based solution)
# TC: O(N)
# SC: O(H)
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        # Pushed P,Q roots pair in stack
        stack = [(p, q)]

        while stack:
            # Popped P,Q roots pair from stack
            p, q = stack.pop()

            if p or q:
                if not p or not q or p.val != q.val:
                    return False

                # Pushed P,Q childs pair in stack
                stack.append((p.left, q.left))
                stack.append((p.right, q.right))

        return True


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    p = list_to_tree([1, 2, 3])
    q = list_to_tree([1, 2, 3])

    exp = True

    res = sol.isSameTree(p, q)

    assert res is exp, (tree_to_list(p), tree_to_list(q), exp, res)

    # Test 2
    p = list_to_tree([1, 2])
    q = list_to_tree([1, None, 2])

    exp = False

    res = sol.isSameTree(p, q)

    assert res is exp, (tree_to_list(p), tree_to_list(q), exp, res)

    # Test 3
    p = list_to_tree([1, 2, 1])
    q = list_to_tree([1, 1, 2])

    exp = False

    res = sol.isSameTree(p, q)

    assert res is exp, (tree_to_list(p), tree_to_list(q), exp, res)
