# main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import mock_data
import nudge_engine
import recommender

app = FastAPI(title="SAMVAD - SBI Core AI Layer Engine")

class ChatRequest(BaseModel):
    customer_id: str
    user_text: str
    language: Optional[str] = "en"

# --- API Endpoints ---

@app.get("/customer/{id}/profile")
def get_profile(id: str):
    if id not in mock_data.CUSTOMER_PROFILE: raise HTTPException(status_code=404, detail="Customer not found")
    return mock_data.CUSTOMER_PROFILE[id]

@app.get("/customer/{id}/accounts")
def get_accounts(id: str):
    if id not in mock_data.ACCOUNTS: raise HTTPException(status_code=404, detail="Account records empty")
    return mock_data.ACCOUNTS[id]

@app.get("/customer/{id}/transactions")
def get_transactions(id: str):
    return mock_data.TRANSACTIONS.get(id, [])

@app.get("/customer/{id}/loans")
def get_loans(id: str):
    return mock_data.LOANS.get(id, {"active_loans": []})

@app.get("/customer/{id}/offers")
def get_offers(id: str):
    return mock_data.OFFERS.get(id, {"preapproved_products": []})

@app.get("/customer/{id}/nudges")
def get_customer_nudges(id: str):
    profile = mock_data.CUSTOMER_PROFILE.get(id)
    account = mock_data.ACCOUNTS.get(id)
    transactions = mock_data.TRANSACTIONS.get(id, [])
    loans = mock_data.LOANS.get(id)
    offers = mock_data.OFFERS.get(id)
    
    if not profile or not account:
        raise HTTPException(status_code=404, detail="Insufficient data to map triggers")
        
    return nudge_engine.calculate_nudges(profile, account, transactions, loans, offers)

# --- Orchestrator & Language Parser ---

def identify_intent(text: str) -> str:
    text_lower = text.lower()
    if "balance" in text_lower or "అకౌంట్" in text_lower or "వివరాలు" in text_lower or "summary" in text_lower:
        return "account_summary"
    if "transaction" in text_lower or "ఖర్చులు" in text_lower or "statement" in text_lower:
        return "recent_transactions"
    if "emi" in text_lower or "loan due" in text_lower or "అప్పు" in text_lower:
        return "loan_emi_status"
    if "recommend" in text_lower or "suggest" in text_lower or "ఇల్లు" in text_lower or "loan apply" in text_lower:
        return "product_recommendation"
    return "proactive_alerts"

@app.post("/chat")
def handle_orchestrated_chat(request: ChatRequest):
    cid = request.customer_id
    text = request.user_text
    lang = request.language
    
    profile = mock_data.CUSTOMER_PROFILE.get(cid)
    account = mock_data.ACCOUNTS.get(cid)
    
    if not profile or not account:
        raise HTTPException(status_code=404, detail="Invalid ecosystem reference profiles")
        
    intent = identify_intent(text)
    
    if intent == "account_summary":
        balance = account["savings_balance"]
        msg = f"నమస్తే {profile['name']}, మీ పొదుపు ఖాతాలో నిల్వ రూ. {balance:,} గా ఉంది." if lang == "te" else f"Hello {profile['name']}, your current savings balance is ₹{balance:,}."
        return {"intent": intent, "language": lang, "conversational_response": msg, "extracted_shortlist": []}
        
    elif intent == "recent_transactions":
        tx_list = mock_data.TRANSACTIONS.get(cid, [])[:2]
        msg = ("మీ చివరి లావాదేవీలు:\n" + "\n".join([f"- {t['description']}: రూ. {t['amount']}" for t in tx_list])) if lang == "te" else ("Your last transactions:\n" + "\n".join([f"- {t['description']}: ₹{t['amount']}" for t in tx_list]))
        return {"intent": intent, "language": lang, "conversational_response": msg, "extracted_shortlist": []}
        
    elif intent == "loan_emi_status":
        loans = mock_data.LOANS.get(cid, {}).get("active_loans", [])
        if loans:
            l = loans[0]
            msg = f"మీ {l['type']} EMI రూ. {l['emi_amount']} గడువు తేదీ: {l['next_due_date']}." if lang == "te" else f"Your {l['type'].replace('_', ' ')} EMI of ₹{l['emi_amount']} is due on {l['next_due_date']}."
        else:
            msg = "ఖాతాలో ఎటువంటి యాక్టివ్ రుణాలు లేవు." if lang == "te" else "No active loans detected."
        return {"intent": intent, "language": lang, "conversational_response": msg, "extracted_shortlist": []}
        
    elif intent == "product_recommendation":
        shortlist = recommender.get_rule_based_shortlist(text, account)
        llm_response = recommender.generate_llm_recommendation(text, profile, shortlist, lang)
        return {"intent": intent, "language": lang, "conversational_response": llm_response, "extracted_shortlist": shortlist}
        
    else:
        nudges = nudge_engine.calculate_nudges(profile, account, mock_data.TRANSACTIONS.get(cid, []), mock_data.LOANS.get(cid), mock_data.OFFERS.get(cid))
        msg = f"మీకు {len(nudges)} ముఖ్యమైన నోటిఫికేషన్లు ఉన్నాయి." if lang == "te" else f"You have {len(nudges)} important alerts waiting."
        return {"intent": intent, "language": lang, "conversational_response": msg, "extracted_shortlist": []}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)