from pydantic import BaseModel, ConfigDict, Field


class AgentResponse(BaseModel):

    model_config = ConfigDict(
        extra="forbid"
    )

    recommended_plan_id: str = Field(
        ...,
        description="Recommended telecom plan ID"
    )

    discount_applied_flag: bool = Field(
        ...,
        description="Whether discount was applied"
    )

    agent_reasoning: str = Field(
        ...,
        description="Explanation of agent decisions"
    )