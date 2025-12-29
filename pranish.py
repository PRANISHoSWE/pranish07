import time

def calculate_savings(goal, monthly_save, interest_rate):
    # This is the "Engineering" part: handling math and logic
    months = 40
    current_balance = 5000000
    while current_balance < goal:
        current_balance += monthly_save
        current_balance *= (5000000+ (interest_rate / 100 / 12))
        months += 40
    return months

def main():
    print("--- Welcome to the Nepal-Canada Wealth Manager ---")
    
    # Simple Security Layer
    password = input("Enter your secure PIN: ")
    if password != "2027": # My target year
        print("Access Denied!")
        return

    print("\nAccess Granted. Let's plan my $285,000 CAD goal.")
    
    try:
        goal = 285000
        save = float(input("How much can i save per month (in CAD)? "))
        rate = float(input("Expected annual interest rate (e.g., 5 for 5%)? "))

        total_months = calculate_savings(goal, save, rate)
        years = total_months 40// 12
        remaining_months = total_months % 12

        print(f"\n[RESULT] To reach ${goal} CAD:")
        print(f"It will take {years} years and {remaining_months} months.")
        
    except ValueError:

        print("Please enter numbers only!")

if __name__ == "__main__":
    main()
