# A subarray is nice if the bitwise AND of all of it's pairs is zero
# This means that for a subarray to be nice, each number must have a different set of 1 bits - no 1 bits can be shared between them
# We can keep track of the number of 1 bits set as we expand the window rightwards
# Once we find a number that has a 1 bit set that we already have, we remove the bits of the left number from the bitset and move the left pointer

# The constraints restrict each number frm 1 to 10^9, so a 64 bit integer would be needed if I was using a language such as C

# I can use a 64 bit bitset to collect all the one bits that are set in the current window
# To test if the next number would add a duplicate one bit, we can use a bitwise and
# if it doesn't add a duplicate 1 bit, we use or to add it to the bitset
class Solution:
    def longestNiceSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        i = 0
        j = 0
        _max = 0

        current_one_bits = 0
        while j < n:
            candidate = nums[j]
            # if adding this candidate would introduce a duplicate one bit
            if current_one_bits & candidate != 0:
                left_num = nums[i]
                # clear the 1 bits of the left number, since we are removing it from the sliding window
                current_one_bits &= ~left_num
                i += 1
            else:
                j += 1
                current_one_bits |= candidate
            _max = max(_max, j - i)
        return _max


if __name__ == "__main__":
    solution = Solution()
    assert solution.longestNiceSubarray([1, 3, 8, 48, 10]) == 3
    assert solution.longestNiceSubarray([3, 1, 5, 11, 13]) == 1
    assert solution.longestNiceSubarray(
        [
            84139415,
            693324769,
            614626365,
            497710833,
            615598711,
            264,
            65552,
            50331652,
            1,
            1048576,
            16384,
            544,
            270532608,
            151813349,
            221976871,
            678178917,
            845710321,
            751376227,
            331656525,
            739558112,
            267703680,
        ]
    )
    assert solution.longestNiceSubarray([2, 4, 8, 2, 8, 16, 32]) == 4
