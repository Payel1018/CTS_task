class UsageAnalyst:

    def __init__(self, llm):
        self.llm = llm

    def execute(self, customer):

        usage_summary = self.llm.analyze_usage(
            customer
        )

        print("\n[Usage Analyst]")
        print(usage_summary)

        return usage_summary