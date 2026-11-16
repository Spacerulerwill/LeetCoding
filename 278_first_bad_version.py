# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:


def isBadVersion(mid: int) -> bool:
    return False


class Solution:
    def firstBadVersion(self, n: int) -> int:
        low = 1
        high = n
        while low <= high:
            mid = (low + high) // 2
            # is this the first bad version?
            # it is the first bad version if mid is bad
            # but mid - 1 is good
            is_mid_bad = isBadVersion(mid)

            if is_mid_bad and mid == 1:
                return mid

            is_before_mid_bad = isBadVersion(mid - 1)

            if is_mid_bad and not is_before_mid_bad:
                return mid

            # both are bad, first bad must be on the left
            if is_mid_bad and is_before_mid_bad:
                high = mid - 1

            if not is_mid_bad and is_before_mid_bad:
                high = mid - 1

            if not is_mid_bad and not is_before_mid_bad:
                low = mid + 1
