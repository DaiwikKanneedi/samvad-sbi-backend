# mock_data.py
import datetime

CUSTOMER_PROFILE = {
    "CUST001": {
        "customer_id": "CUST001",
        "name": "Lakshmi",
        "preferred_language": "te",
        "age": 34,
        "occupation": "Software employee",
        "monthly_income": 72000,
        "city": "Vijayawada",
        "risk_profile": "moderate"
    }
}

ACCOUNTS = {
    "CUST001": {
        "customer_id": "CUST001",
        "savings_balance": 231500,
        "avg_monthly_balance": 198000,
        "salary_account": True
    }
}

TRANSACTIONS = {
    "CUST001": [
        {"date": "2026-06-01", "type": "credit", "category": "salary", "amount": 72000, "description": "TCS Salary Credit"},
        {"date": "2026-06-02", "type": "debit", "category": "rent", "amount": 15000, "description": "HDFC Houserent UPI"},
        {"date": "2026-06-05", "type": "debit", "category": "sip", "amount": 10000, "description": "SBI Mutual Fund SIP"},
        {"date": "2026-06-15", "type": "debit", "category": "grocery", "amount": 2450, "description": "Blinkit UPI"},
        {"date": "2026-06-20", "type": "debit", "category": "bill_payment", "amount": 1200, "description": "APSPDCL Electricity"}
    ]
}

LOANS = {
    "CUST001": {
        "customer_id": "CUST001",
        "active_loans": [
            {
                "type": "bike_loan",
                "emi_amount": 4200,
                "next_due_date": "2026-06-27"
            }
        ]
    }
}

OFFERS = {
    "CUST001": {
        "customer_id": "CUST001",
        "preapproved_products": ["home_loan", "fd_special_rate"]
    }
}

PRODUCT_CATALOG = [
    {
        "product_id": "home_loan",
        "product_name": "SBI MaxGain Home Loan",
        "target_customer": "Salaried individuals looking to buy house/apartment",
        "eligibility_hint": "Monthly income > ₹35,000, good credit score",
        "benefit_summary": "Interest rates starting at 8.40%, surplus funds liquidity feature",
        "example_use_cases": ["Buying a flat in Vijayawada", "Constructing a house"]
    },
    {
        "product_id": "personal_loan",
        "product_name": "SBI Real Time Xpress Credit",
        "target_customer": "Salaried individuals needing immediate personal funds",
        "eligibility_hint": "Salary account with SBI, clean repayment history",
        "benefit_summary": "Instant paperless disbursement via YONO app",
        "example_use_cases": ["Medical emergency", "Family wedding expenses"]
    },
    {
        "product_id": "education_loan",
        "product_name": "SBI Student Loan Scheme",
        "target_customer": "Students pursuing higher education in India or abroad",
        "eligibility_hint": "Secured admission in recognized institution",
        "benefit_summary": "Low interest rates, moratorium period up to course duration + 1 year",
        "example_use_cases": ["B.Tech college fees", "MS abroad funding"]
    },
    {
        "product_id": "fd_special_rate",
        "product_name": "SBI Amrit Kalash FD (400 Days)",
        "target_customer": "Individuals looking for high returns with zero risk",
        "eligibility_hint": "Minimum investment ₹10,000",
        "benefit_summary": "Special interest rate of 7.10% for general public, 7.60% for senior citizens",
        "example_use_cases": ["Parking idle savings balance for better yield"]
    },
    {
        "product_id": "auto_sweep",
        "product_name": "SBI Savings Plus (Auto-Sweep System)",
        "target_customer": "Savings account holders with fluctuating surplus funds",
        "eligibility_hint": "Threshold savings balance > ₹35,000",
        "benefit_summary": "Automatically links surplus savings money to high-yielding corporate FDs",
        "example_use_cases": ["Earning FD interest without locking up money completely"]
    }
]