MAX_DISCOUNT = 20


def validate_discount(proposed_discount):

    if proposed_discount > MAX_DISCOUNT:

        print("\n[GUARDRAIL ACTIVATED]")
        print(
            f"Proposed discount ${proposed_discount} "
            f"exceeds the allowed limit of "
            f"${MAX_DISCOUNT}."
        )

        print("Overriding discount to $20.")

        return MAX_DISCOUNT
    else :
        if proposed_discount < 0 :
            return 0
    return proposed_discount