from pydantic import BaseModel, ValidationError

class TicketAction(BaseModel):
    ticket_id: int
    priority: str

# 1. Generate the exact JSON Schema the API expects
schema = TicketAction.model_json_schema()

# 2. Safely parse and validate raw JSON returned by an LLM
llm_output = '{"ticket_id": 402, "priority": "high"}'
try:
    action = TicketAction.model_validate_json(llm_output)
    print(f"Ticket #{action.ticket_id} -> {action.priority}")
except ValidationError as e:
    print("LLM returned invalid structure:", e)