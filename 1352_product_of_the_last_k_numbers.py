class ProductOfNumbers:
    def __init__(self):
        self.prefix = []
        self.zeroes = []

    def add(self, num: int) -> None:
        # running product
        if len(self.prefix) == 0:
            if num == 0:
                self.prefix.append(1)
                self.zeroes.append(1)
            else:
                self.prefix.append(num)
                self.zeroes.append(0)
        else:
            last = self.prefix[-1]
            if num == 0:
                self.prefix.append(1)
                self.zeroes.append(self.zeroes[-1] + 1)
            else:
                self.prefix.append(num * last)
                self.zeroes.append(self.zeroes[-1])

    def getProduct(self, k: int) -> int:
        # check if there is a zero
        if k == len(self.prefix):
            if self.zeroes[-1] > 0:
                return 0
            return self.prefix[-1]

        if self.zeroes[-1] - self.zeroes[-k - 1] > 0:
            return 0

        divisor = self.prefix[-k - 1]
        if divisor == 0:
            return 0
        return self.prefix[-1] // divisor


if __name__ == "__main__":
    productOfNumbers = ProductOfNumbers()
    productOfNumbers.add(3)
    productOfNumbers.add(0)
    productOfNumbers.add(2)
    productOfNumbers.add(5)
    productOfNumbers.add(4)
    assert productOfNumbers.getProduct(2) == 20
    assert productOfNumbers.getProduct(3) == 40
    assert productOfNumbers.getProduct(4) == 0
    productOfNumbers.add(8)
    assert productOfNumbers.getProduct(2) == 32
