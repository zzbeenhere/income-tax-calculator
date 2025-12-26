
def compute_tax(status, income):
    tax = 0.0

    if status == 0:  # Single
        brackets = [
            (8350, 0.10),
            (33950, 0.15),
            (82250, 0.25),
            (171550, 0.28),
            (372950, 0.33),
            (float('inf'), 0.35)
        ]

    elif status == 1:  # Married Filing Jointly / Qualifying Widow(er)
        brackets = [
            (16700, 0.10),
            (67900, 0.15),
            (137050, 0.25),
            (208850, 0.28),
            (372950, 0.33),
            (float('inf'), 0.35)
        ]

    elif status == 2:  # Married Filing Separately
        brackets = [
            (8350, 0.10),
            (33950, 0.15),
            (68525, 0.25),
            (104425, 0.28),
            (186475, 0.33),
            (float('inf'), 0.35)
        ]

    elif status == 3:  # Head of Household
        brackets = [
            (11950, 0.10),
            (45500, 0.15),
            (117450, 0.25),
            (190200, 0.28),
            (372950, 0.33),
            (float('inf'), 0.35)
        ]

    else:
        return None  # invalid status

    previous_limit = 0

    for limit, rate in brackets:
        if income > limit:
            tax += (limit - previous_limit) * rate
            previous_limit = limit
        else:
            tax += (income - previous_limit) * rate
            break

    return tax


# -------- Main Program --------
status = int(input("Enter filing status (0=Single, 1=Married Joint, 2=Married Separate, 3=Head of Household): "))
income = float(input("Enter taxable income: "))

tax = compute_tax(status, income)

if tax is None:
    print("Invalid filing status entered.")
else:
    print(f"Your income tax is: ${tax:.2f}")
