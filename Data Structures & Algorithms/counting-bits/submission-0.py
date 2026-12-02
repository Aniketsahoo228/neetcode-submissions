class Solution:
    def countBits(self, n: int) -> List[int]:
        data = []

        for i in range(n + 1):
            rem = i
            val = 0

            while rem >= 1:
                if rem % 2 == 1:
                    val += 1

                rem = rem // 2

            data.append(val)

        return data