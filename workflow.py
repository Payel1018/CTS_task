class SupportRetentionEngine:

    def __init__(self):

        self.llm = MockLLM()

        self.usage_analyst = agent1_usage(self.llm)
        self.plan_advisor = agent2_plan(self.llm)
        self.retention_specialist = agent3_retain(
            self.llm
        )

    def execute(self, customer_id):

        state = state(customer_id)

        print("\n================================")
        print("AGENTIC SUPPORT ENGINE STARTED")
        print("================================")

        # STEP 1: Retrieve customer details
        print("\n[DATABASE TOOL]")

        state.customer = query_customer_db(
            state.customer_id
        )

        customer = state.customer

        print(
            f"Customer retrieved: {customer['name']}"
        )

        # STEP 2: Usage Analyst
        state.usage_summary = (
            self.usage_analyst.execute(customer)
        )

        state.agent_reasoning.append(
            "Usage Analyst: " + state.usage_summary
        )

        # STEP 3: Plan Advisor
        state.recommended_plan_id = (
            self.plan_advisor.execute(customer)
        )

        state.agent_reasoning.append(
            "Plan Advisor: Recommended "
            + state.recommended_plan_id
        )

        # STEP 4: Retention Specialist
        state.proposed_discount = (
            self.retention_specialist.execute(customer)
        )

        # STEP 5: Apply hard-coded guardrail
        state.approved_discount = validate_discount(
            state.proposed_discount
        )

        state.agent_reasoning.append(
            f"Retention Specialist: Proposed "
            f"${state.proposed_discount}/month discount."
        )

        state.agent_reasoning.append(
            f"Guardrail: Approved discount is "
            f"${state.approved_discount}/month."
        )

        # STEP 6: Generate final response
        reasoning = " ".join(state.agent_reasoning)

        final_response = agent_resp(
            recommended_plan_id=state.recommended_plan_id,
            discount_applied_flag=(
                state.approved_discount > 0
            ),
            agent_reasoning=reasoning
        )

        print("\n================================")
        print("FINAL VALIDATED RESPONSE")
        print("================================")

        print(final_response.model_dump_json(indent=4))

        return final_response


