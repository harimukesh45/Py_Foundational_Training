class DiscountRule:

    def __init__(self, name, percentage):

        self.name = name
        self.percentage = percentage

    def calculate(self, fee):

        discount = fee * self.percentage / 100

        return fee - discount

    def __call__(self, fee):

        return self.calculate(fee)