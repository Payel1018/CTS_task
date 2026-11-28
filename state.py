class AgentState:

    def __init__(self, customer_id):

        self.customer_id = customer_id
        self.customer = None

        self.usage_summary = None
        self.recommended_plan_id = None

        self.proposed_discount = 0
        self.approved_discount = 0

        self.agent_reasoning = []