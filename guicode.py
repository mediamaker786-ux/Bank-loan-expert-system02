import tkinter as tk
from tkinter import ttk


# ---------------- EXPERT SYSTEM ----------------
class BankLoanExpertSystem:
    def __init__(self, age, income, credit_score, employment_years,
                 existing_loans, loan_amount, collateral, bankruptcy):

        self.age = age
        self.income = income
        self.credit_score = credit_score
        self.employment_years = employment_years
        self.existing_loans = existing_loans
        self.loan_amount = loan_amount
        self.collateral = collateral
        self.bankruptcy = bankruptcy

    def evaluate(self):

        if self.age < 18:
            return "❌ NOT ELIGIBLE – Applicant below legal age"

        if self.credit_score < 450:
            return "❌ NOT ELIGIBLE – Extremely poor credit score"

        if self.bankruptcy:
            return "❌ NOT ELIGIBLE – Bankruptcy history detected"

        if self.income < 20000:
            return "❌ NOT ELIGIBLE – Income below minimum threshold"

        if self.loan_amount > 500000 and self.income < 40000:
            return "❌ NOT ELIGIBLE – Loan amount too high for income"

        if 450 <= self.credit_score < 550 and self.collateral:
            return "⚠️ CONDITIONALLY ELIGIBLE – Secured loan required"

        if self.income < 30000 and self.collateral:
            return "⚠️ CONDITIONALLY ELIGIBLE – Income offset by collateral"

        if self.employment_years < 1:
            return "⚠️ CONDITIONALLY ELIGIBLE – Short employment history"

        if self.existing_loans >= 3:
            return "⚠️ CONDITIONALLY ELIGIBLE – High existing debt"

        if 550 <= self.credit_score < 650:
            return "⚠️ CONDITIONALLY ELIGIBLE – Average credit score"

        if self.credit_score >= 800:
            return "✅ ELIGIBLE – Excellent credit score"

        if self.income >= 80000:
            return "✅ ELIGIBLE – High income applicant"

        if self.income >= 50000 and self.employment_years >= 2:
            return "✅ ELIGIBLE – Stable income and employment"

        if self.credit_score >= 700:
            return "✅ ELIGIBLE – Strong credit profile"

        if self.existing_loans == 0 and self.credit_score >= 650:
            return "✅ ELIGIBLE – No existing debt"

        if self.loan_amount <= 100000 and self.credit_score >= 650:
            return "✅ ELIGIBLE – Low loan risk"

        if self.collateral and self.credit_score >= 600:
            return "✅ ELIGIBLE – Collateral-backed approval"

        if self.loan_amount > 300000 and self.collateral:
            return "⚠️ CONDITIONALLY ELIGIBLE – High-value secured loan"

        if self.credit_score < 550 and not self.collateral:
            return "❌ NOT ELIGIBLE – Low credit without collateral"

        return "❌ NOT ELIGIBLE – Does not meet approval criteria"


# ---------------- GUI ----------------
def evaluate_loan():
    try:
        system = BankLoanExpertSystem(
            int(age.get()),
            int(income.get()),
            int(credit.get()),
            int(employment.get()),
            int(loans.get()),
            int(amount.get()),
            collateral.get() == "Yes",
            bankruptcy.get() == "Yes"
        )

        result = system.evaluate()
        result_label.config(text=result)

        if "ELIGIBLE" in result:
            result_label.config(fg="#1e7f34")
        elif "CONDITIONALLY" in result:
            result_label.config(fg="#c47f00")
        else:
            result_label.config(fg="#b30000")

    except:
        result_label.config(text="⚠️ Please enter valid numeric values", fg="#b30000")


# Window
root = tk.Tk()
root.title("Bank Loan Eligibility Expert System")
root.geometry("520x640")
root.configure(bg="#f2f6fa")

# Title
tk.Label(
    root,
    text="🏦 Bank Loan Eligibility Expert System",
    font=("Arial", 18, "bold"),
    bg="#003366",
    fg="white",
    pady=10
).pack(fill="x")

# Frame
frame = tk.Frame(root, bg="#f2f6fa", padx=20, pady=20)
frame.pack(fill="both", expand=True)

# Input helper
def labeled_entry(label_text):
    tk.Label(frame, text=label_text, bg="#f2f6fa").pack(anchor="w")
    entry = tk.Entry(frame)
    entry.pack(fill="x", pady=5)
    return entry


age = labeled_entry("Age")
income = labeled_entry("Annual Income")
credit = labeled_entry("Credit Score")
employment = labeled_entry("Employment Years")
loans = labeled_entry("Existing Loans")
amount = labeled_entry("Loan Amount")

# Dropdowns
tk.Label(frame, text="Collateral Available", bg="#f2f6fa").pack(anchor="w")
collateral = ttk.Combobox(frame, values=["Yes", "No"], state="readonly")
collateral.set("No")
collateral.pack(fill="x", pady=5)

tk.Label(frame, text="Bankruptcy History", bg="#f2f6fa").pack(anchor="w")
bankruptcy = ttk.Combobox(frame, values=["Yes", "No"], state="readonly")
bankruptcy.set("No")
bankruptcy.pack(fill="x", pady=5)

# Button
tk.Button(
    frame,
    text="Evaluate Loan",
    bg="#003366",
    fg="white",
    font=("Arial", 12, "bold"),
    command=evaluate_loan
).pack(pady=15, fill="x")

# Result
result_label = tk.Label(
    frame,
    text="Decision will appear here",
    font=("Arial", 12, "bold"),
    bg="#f2f6fa"
)
result_label.pack(pady=20)

root.mainloop()
