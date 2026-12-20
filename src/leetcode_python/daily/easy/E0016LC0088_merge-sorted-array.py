class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        right = m + n - 1
        m -= 1
        n -= 1

        while n >= 0:
            if m >= 0 and nums1[m] > nums2[n]:
                nums1[right] = nums1[m]
                m -= 1
            else:
                nums1[right] = nums2[n]
                n -= 1
            right -= 1


if __name__ == '__main__':
    sol = Solution()

    # Test 1
    nums1 = [1, 2, 3, 0, 0, 0]
    m = 3
    nums2 = [2, 5, 6]
    n = 3

    exp = [1, 2, 2, 3, 5, 6]

    sol.merge(nums1, m, nums2, n)

    assert nums1 == exp, (nums1, m, nums2, n, exp)

    # Test 2
    nums1 = [1]
    m = 1
    nums2: list[int] = []
    n = 0

    exp = [1]

    sol.merge(nums1, m, nums2, n)

    assert nums1 == exp, (nums1, m, nums2, n, exp)

    # Test 3
    nums1 = [0]
    m = 0
    nums2 = [1]
    n = 1

    exp = [1]

    sol.merge(nums1, m, nums2, n)

    assert nums1 == exp, (nums1, m, nums2, n, exp)
