#validate amount

validate_amount = lambda o:o.amount > 0

#valid pincode

validate_pin = lambda o:len(str(o.pincode))==6 and str(o.pincode).isdigit() and str(o.pincode).startswith('6')

#stock validation

stock_validation = lambda o:o.stock > 0

#coupon

valid_coupon = lambda o: not o.coupon_expired


# Rule 5: Payment validation

valid_payment = lambda o: o.payment_mode in [
    "UPI", "Card", "COD"
]