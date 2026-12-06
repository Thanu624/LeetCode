class RangeModule:

    def __init__(self):
        self.intervals = []

    def addRange(self, left: int, right: int) -> None:
        result = []
        inserted = False

        for start, end in self.intervals:

            if end < left:
                result.append([start, end])

            elif start > right:
                if not inserted:
                    result.append([left, right])
                    inserted = True

                result.append([start, end])

            else:
                left = min(left, start)
                right = max(right, end)

        if not inserted:
            result.append([left, right])

        self.intervals = result

    def queryRange(self, left: int, right: int) -> bool:

        for start, end in self.intervals:

            if start <= left and right <= end:
                return True

            if start > left:
                return False

        return False

    def removeRange(self, left: int, right: int) -> None:

        result = []

        for start, end in self.intervals:

            if end <= left or start >= right:
                result.append([start, end])

            else:

                if start < left:
                    result.append([start, left])

                if end > right:
                    result.append([right, end])

        self.intervals = result