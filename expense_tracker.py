from crewai import Agent, Task, Crew, LLM
from crewai.tools import tool
import json
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

@tool("Add Expense")
def add_expense(amount: float, category: str, description: str) -> str:
    """Add a new expense. Amount in dollars, category like 'food' or 'transport', description of what was bought."""
    expense = {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "amount": float(amount),
        "category": category.lower(),
        "description": description
    }
    
    try:
        with open("expenses.json", "r") as f:
            expenses = json.load(f)
    except FileNotFoundError:
        expenses = []
    
    expenses.append(expense)
    
    with open("expenses.json", "w") as f:
        json.dump(expenses, f, indent=2)
    
    return f"✅ Added ${amount} for {category}"

@tool("View All Expenses")
def view_expenses() -> str:
    """View all recorded expenses with total and expense numbers for deletion."""
    try:
        with open("expenses.json", "r") as f:
            expenses = json.load(f)
        
        if not expenses:
            return "No expenses yet."
        
        # Get currency symbol
        try:
            with open("settings.json", "r") as sf:
                settings = json.load(sf)
                symbol = settings.get('symbol', '$')
        except FileNotFoundError:
            symbol = '$'
        
        total = sum(e['amount'] for e in expenses)
        result = f"💰 Total: {symbol}{total:.2f}\n\n"
        
        for i, e in enumerate(expenses, 1):  # Start counting from 1
            result += f"{i}. {e['date']}: {symbol}{e['amount']:.2f} - {e['category']} ({e['description']})\n"
        
        return result
    except FileNotFoundError:
        return "No expenses yet."

@tool("Monthly Summary")
def monthly_summary() -> str:
    """Get current month's expense summary by category."""
    try:
        with open("expenses.json", "r") as f:
            expenses = json.load(f)
        
        # Get currency symbol
        try:
            with open("settings.json", "r") as sf:
                settings = json.load(sf)
                symbol = settings.get('symbol', '$')
        except FileNotFoundError:
            symbol = '$'
        
        month = datetime.now().strftime("%Y-%m")
        month_exp = [e for e in expenses if e['date'].startswith(month)]
        
        if not month_exp:
            return "No expenses this month."
        
        total = sum(e['amount'] for e in month_exp)
        
        by_cat = {}
        for e in month_exp:
            cat = e['category']
            by_cat[cat] = by_cat.get(cat, 0) + e['amount']
        
        result = f"📅 This Month: {symbol}{total:.2f}\n\n"
        for cat, amt in sorted(by_cat.items(), key=lambda x: x[1], reverse=True):
            result += f"  • {cat.title()}: {symbol}{amt:.2f}\n"
        
        return result
    except FileNotFoundError:
        return "No expenses this month."

@tool("Delete Expense")
def delete_expense(expense_number: int) -> str:
    """Delete an expense by its number. Use 'View All Expenses' first to see the numbers."""
    try:
        with open("expenses.json", "r") as f:
            expenses = json.load(f)
        
        if not expenses:
            return "No expenses to delete."
        
        # Check if number is valid
        if expense_number < 1 or expense_number > len(expenses):
            return f"Invalid expense number. Please use a number between 1 and {len(expenses)}."
        
        # Delete (remember lists are 0-indexed, but we show 1-indexed to users)
        deleted = expenses.pop(expense_number - 1)
        
        # Save
        with open("expenses.json", "w") as f:
            json.dump(expenses, f, indent=2)
        
        return f"✅ Deleted: ${deleted['amount']:.2f} - {deleted['category']} ({deleted['description']})"
        
    except FileNotFoundError:
        return "No expenses to delete."

@tool("Set Currency")
def set_currency(currency_code: str) -> str:
    """Set the currency for displaying expenses. Use codes like USD, EUR, GBP, INR, JPY."""
    
    # Currency symbols
    symbols = {
        'USD': '$',
        'EUR': '€',
        'GBP': '£',
        'INR': '₹',
        'JPY': '¥',
        'AUD': 'A$',
        'CAD': 'C$',
        'CNY': '¥'
    }
    
    currency_upper = currency_code.upper()
    
    if currency_upper not in symbols:
        return f"Currency {currency_code} not supported. Available: {', '.join(symbols.keys())}"
    
    # Save to settings
    settings = {'currency': currency_upper, 'symbol': symbols[currency_upper]}
    with open("settings.json", "w") as f:
        json.dump(settings, f, indent=2)
    
    return f"✅ Currency set to {currency_upper} ({symbols[currency_upper]})"

@tool("Get Currency Symbol")
def get_currency_symbol() -> str:
    """Get the current currency symbol being used."""
    try:
        with open("settings.json", "r") as f:
            settings = json.load(f)
            return settings['symbol']
    except FileNotFoundError:
        return '$'  # Default to USD

# Agent
agent = Agent(
    role='Finance Assistant',
    goal='Track expenses accurately',
    backstory='Helpful assistant that extracts expense details from natural language.',
    tools=[add_expense, view_expenses, monthly_summary, delete_expense, set_currency, get_currency_symbol],  # ← Added new tools
    verbose=True,
    llm='gemini/gemini-2.0-flash-exp'
)

def ask(msg: str):
    task = Task(description=msg, agent=agent, expected_output='Response about expenses')
    crew = Crew(agents=[agent], tasks=[task], verbose=True)
    return crew.kickoff()

if __name__ == "__main__":
    print("💰 EXPENSE TRACKER\n")
    print("Try:")
    print("  • 'I spent $45 on groceries'")
    print("  • 'Show all expenses'")
    print("  • 'Delete expense number 3'")
    print("  • 'Set currency to EUR'")
    print("  • 'Monthly summary'\n")
    
    while True:
        user = input("You: ")
        if user.lower() in ['quit', 'exit', 'q']:
            break
        
        if user.strip():
            print("\n🤖 ", end="")
            print(ask(user))
            print()