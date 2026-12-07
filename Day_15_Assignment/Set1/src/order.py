class Order:

    def __init__(self, order_id, amount, pincode,
                 stock, coupon_expired, payment_mode):

        self.order_id = order_id
        self.amount = amount
        self.pincode = pincode
        self.stock = stock
        self.coupon_expired = coupon_expired
        self.payment_mode = payment_mode

        