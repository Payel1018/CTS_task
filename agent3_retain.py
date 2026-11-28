class RetentionSpecialist:

    def __init__(self, llm):
        self.llm = llm

    def execute(self, customer):

        proposed_discount = self.llm.recommend_discount(
            customer
        )

        print("\n[Retention Specialist]")
        print(
            f"Proposed Discount: ${proposed_discount}/month"
        )

        return proposed_discount