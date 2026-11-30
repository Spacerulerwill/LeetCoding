class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.customers = 0
        self.n = n
        self.map = {product: price for product, price in zip(products, prices)}
        self.discount = discount

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customers += 1
        subtotal = 0
        for product, amount in zip(product, amount):
            price = self.map[product] * amount
            subtotal += price
        if self.customers % self.n == 0:
            subtotal = subtotal * ((100 - self.discount) / 100)
        return subtotal
