# recommender.py
from mock_data import PRODUCT_CATALOG
import os
from openai import OpenAI

# Initialize client using Groq's API endpoint base
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY", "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")
)

def get_rule_based_shortlist(user_text, account_info):
    text_lower = user_text.lower()
    shortlist = []
    
    if "home" in text_lower or "ఇల్లు" in text_lower or "rent" in text_lower:
        shortlist.append(next(p for p in PRODUCT_CATALOG if p["product_id"] == "home_loan"))
        
    if "personal" in text_lower or "emergency" in text_lower or "పెళ్లి" in text_lower:
        shortlist.append(next(p for p in PRODUCT_CATALOG if p["product_id"] == "personal_loan"))

    if "education" in text_lower or "చదువు" in text_lower or "college" in text_lower:
        shortlist.append(next(p for p in PRODUCT_CATALOG if p["product_id"] == "education_loan"))

    if account_info.get("savings_balance", 0) > 50000 or "fd" in text_lower or "స్థిర డిపాజిట్" in text_lower:
        shortlist.append(next(p for p in PRODUCT_CATALOG if p["product_id"] == "fd_special_rate"))
        shortlist.append(next(p for p in PRODUCT_CATALOG if p["product_id"] == "auto_sweep"))

    if not shortlist:
        shortlist = PRODUCT_CATALOG[:2]
        
    return shortlist

def generate_llm_recommendation(user_text, profile, shortlist, target_lang):
    prompt = f"""
    You are SAMVAD, an intelligent banking advisor for State Bank of India (SBI).
    Analyze the customer profile and shortlisted financial products below to answer the user query accurately.
    
    Customer Profile:
    - Age: {profile['age']}
    - Occupation: {profile['occupation']}
    - Income: {profile['monthly_income']}/month
    
    Shortlisted Products:
    {shortlist}
    
    User Query: "{user_text}"
    Target Language Code: {target_lang} (en=English, te=Telugu)
    
    Format your response structurally as requested below:
    **Best Recommendation**: [Product Name]
    **Why it matches your profile**: [Provide 2 targeted reasons based on income/occupation]
    **Eligibility Check Note**: [Summary of what they need]
    **Call to Action**: [Direct instruction on how to activate via YONO]
    
    CRITICAL: Translate the response completely into the target language. Keep financial values accurate and untranslated.
    """
    
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-specdec",  
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error executing recommendation engine context: {str(e)}"# recommender.py
from mock_data import PRODUCT_CATALOG
import os
from openai import OpenAI

# Initialize client using Groq's API endpoint base
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY", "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")
)

def get_rule_based_shortlist(user_text, account_info):
    text_lower = user_text.lower()
    shortlist = []
    
    if "home" in text_lower or "ఇల్లు" in text_lower or "rent" in text_lower:
        shortlist.append(next(p for p in PRODUCT_CATALOG if p["product_id"] == "home_loan"))
        
    if "personal" in text_lower or "emergency" in text_lower or "పెళ్లి" in text_lower:
        shortlist.append(next(p for p in PRODUCT_CATALOG if p["product_id"] == "personal_loan"))

    if "education" in text_lower or "చదువు" in text_lower or "college" in text_lower:
        shortlist.append(next(p for p in PRODUCT_CATALOG if p["product_id"] == "education_loan"))

    if account_info.get("savings_balance", 0) > 50000 or "fd" in text_lower or "స్థిర డిపాజిట్" in text_lower:
        shortlist.append(next(p for p in PRODUCT_CATALOG if p["product_id"] == "fd_special_rate"))
        shortlist.append(next(p for p in PRODUCT_CATALOG if p["product_id"] == "auto_sweep"))

    if not shortlist:
        shortlist = PRODUCT_CATALOG[:2]
        
    return shortlist

def generate_llm_recommendation(user_text, profile, shortlist, target_lang):
    prompt = f"""
    You are SAMVAD, an intelligent banking advisor for State Bank of India (SBI).
    Analyze the customer profile and shortlisted financial products below to answer the user query accurately.
    
    Customer Profile:
    - Age: {profile['age']}
    - Occupation: {profile['occupation']}
    - Income: {profile['monthly_income']}/month
    
    Shortlisted Products:
    {shortlist}
    
    User Query: "{user_text}"
    Target Language Code: {target_lang} (en=English, te=Telugu)
    
    Format your response structurally as requested below:
    **Best Recommendation**: [Product Name]
    **Why it matches your profile**: [Provide 2 targeted reasons based on income/occupation]
    **Eligibility Check Note**: [Summary of what they need]
    **Call to Action**: [Direct instruction on how to activate via YONO]
    
    CRITICAL: Translate the response completely into the target language. Keep financial values accurate and untranslated.
    """
    
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-specdec",  
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error executing recommendation engine context: {str(e)}"