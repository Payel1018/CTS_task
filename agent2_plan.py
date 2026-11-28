class PlanAdvisor:

    def __init__(self, llm):
        self.llm = llm

    def execute(self, customer):

        recommended_plan = self.llm.recommend_plan(
            customer
        )

        plan_details = PLAN_DB[recommended_plan]

        print("\n[Plan Advisor]")
        print(
            f"Recommended Plan: {recommended_plan}"
        )
        print(
            f"Plan Name: {plan_details['plan_name']}"
        )
        print(
            f"Monthly Price: ${plan_details['monthly_price']}"
        )

        return recommended_plan