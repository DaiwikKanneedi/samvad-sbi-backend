# nudge_engine.py
from datetime import datetime, date

def calculate_nudges(profile, account, transactions, loans, offers):
    nudges = []
    
    # 1. EMI Due Soon Rule
    if loans and "active_loans" in loans:
        for loan in loans["active_loans"]:
            due_date = datetime.strptime(loan["next_due_date"], "%Y-%m-%d").date()
            days_left = (due_date - date(2026, 6, 25)).days  # Simulating today is June 25, 2026
            if 0 <= days_left <= 3:
                nudges.append({
                    "type": "emi_due",
                    "priority": "high",
                    "title": "EMI due soon",
                    "message": f"Your {loan['type'].replace('_', ' ')} EMI of ₹{loan['emi_amount']} is due in {days_left} days."
                })

    # 2. FD Opportunity from Idle Balance
    if account and account.get("savings_balance", 0) > 150000:
        nudges.append({
            "type": "fd_opportunity",
            "priority": "medium",
            "title": "Idle savings detected",
            "message": f"You have ₹{account['savings_balance']:,} resting in savings. Consider an SBI FD for higher returns."
        })

    # 3. Salary + Rent Pattern -> Home Loan Lead
    has_salary = any(t["category"] == "salary" for t in transactions)
    has_rent = any(t["category"] == "rent" for t in transactions)
    if has_salary and has_rent:
        nudges.append({
            "type": "home_loan_lead",
            "priority": "medium",
            "title": "Build your own Asset",
            "message": "We noticed your consistent rent payments. Swap your rent for a home EMI with an SBI MaxGain Home Loan."
        })

    # 4. Low Balance Alert
    if account and account.get("savings_balance", 0) < 5000:
        nudges.append({
            "type": "low_balance",
            "priority": "high",
            "title": "Low balance alert",
            "message": "Your account balance is dangerously close to minimum requirement limits."
        })

    # 5. Pre-approved Offer Reminder
    if offers and "preapproved_products" in offers:
        for offer in offers["preapproved_products"]:
            product_clean = offer.replace("_", " ").title()
            nudges.append({
                "type": "preapproved_offer",
                "priority": "high",
                "title": "Exclusive pre-approved offer",
                "message": f"Good news! You have a pre-approved offer for {product_clean} available on your profile right now."
            })
            
    return nudges