from pydantic import BaseModel, Field

class LeadExtraction(BaseModel):
    company_name: str
    contact_email: str
    budget_usd: int = Field(description="Estimated budget in whole dollars")
    is_urgent: bool = False

# Validates types automatically (even converts "5000" -> 5000)
lead = LeadExtraction(company_name="Acme", contact_email="a@acme.com", budget_usd="5000")
print(lead.budget_usd, type(lead.budget_usd))