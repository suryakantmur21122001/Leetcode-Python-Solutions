# LeetCode 3545: Minimum Deletions for At Most K Distinct Characters
# Difficulty: Easy

class Solution:
    def minDeletion(self, s: str, k: int) -> int:

        distinct_char = ""

        for i in s:
            if i not in distinct_char:
                distinct_char += i

        distinct_char_count = len(distinct_char)

        if distinct_char_count <= k:
            return 0

        count_of_characters = []

        for i in distinct_char:
            count_of_characters.append(s.count(i))

        count_of_characters.sort()

        return sum(count_of_characters[:distinct_char_count-k])
