# always try to add a bucket on the left
# if we can't add a bucket on the left, only add one on the right if there is no hamster at position i + 2 (because that one will add to its left)


class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)

        # impossible to feed
        if n == 1:
            if hamsters[0] == ".":
                return 0
            else:
                return -1

        def is_hamster_at(i: int):
            if i < 0 or i >= n:
                return False
            return hamsters[i] == "H"

        buckets = 0
        i = 0
        while i < n:
            # impossible
            cur = hamsters[i]
            if (
                cur == "H"
                and (i == 0 or hamsters[i - 1] == "H")
                and (i == n - 1 or hamsters[i + 1] == "H")
            ):
                return -1

            if cur == ".":
                i += 1
                continue

            # right bucket placement
            if not is_hamster_at(i + 1):
                buckets += 1
                # skip the bucket itself and the potential hamster after which would be fed by the same bucket
                i += 3
                continue

            elif not is_hamster_at(i - 1):
                buckets += 1
                i += 1
                continue

            i += 1
        return buckets


if __name__ == "__main__":
    solution = Solution()
    print(solution.minimumBuckets(".....H....."))
