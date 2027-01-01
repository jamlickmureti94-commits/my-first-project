amount_kes = float(input("Enter the amount in kes: "))

if amount_kes <= 0:
    print("Amount must be greater than zero.")
else:
    if amount_kes <= 100:
        fee = 0
    elif amount_kes <= 500:
        fee = 11
    elif amount_kes <= 1000:
        fee = 15
    elif amount_kes <= 1500:
        fee = 20
    elif amount_kes <= 2500:
        fee = 25
    elif amount_kes <= 3500:
        fee = 30
    elif amount_kes <= 5000:
        fee = 35
    else:
        fee = 55

    total_amount = amount_kes + fee
    print(f"The fee is {fee} kes.")
    print(f"The total amount to be paid is {total_amount} kes.")
