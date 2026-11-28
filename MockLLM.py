class MockLLM:

    def analyze_usage(self, customer):

        data = customer["data_usage"]
        voice = customer["voice_usage"]

        if data > 10 or voice > 300:
            return (
                f"Customer consumes {data} GB data "
                f"and {voice} voice minutes monthly. "
                "Current plan may be insufficient."
            )

        return (
            f"Customer consumes {data} GB data "
            f"and {voice} voice minutes monthly. "
            "Current plan appears sufficient."
        )

    def recommend_plan(self, customer):

        data = customer["data_usage"]
        voice = customer["voice_usage"]
        sms = customer["sms_usage"]

        # Find the cheapest plan that meets usage.
        suitable_plans = []

        for plan_id, plan in PLAN_DB.items():

            if (
                plan["data_limit"] >= data
                and plan["voice_limit"] >= voice
                and plan["sms_limit"] >= sms
            ):
                suitable_plans.append(
                    (plan_id, plan["monthly_price"])
                )

        if not suitable_plans:
            raise ValueError("No suitable plan found")

        suitable_plans.sort(key=lambda x: x[1])

        return suitable_plans[0][0]

    def recommend_discount(self, customer):

        sentiment = customer["sentiment"]
        churn_risk = customer["churn_risk"]

        if sentiment == "negative" and churn_risk == "high":
            return 35

        elif sentiment == "negative":
            return 10

        return 0