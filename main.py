from datetime import date, timedelta

# Interest rate periods (start date inclusive, end date exclusive, annual rate in decimal)
rate_periods = [
    (date(2023, 12, 15), date(2024, 4, 1), 0.046),
    (date(2024, 4, 1), date(2024, 11, 1), 0.042),
    (date(2024, 11, 1), date(2025, 1, 1), 0.036),
    (date(2025, 1, 1), date(2025, 7, 1), 0.033),
    (date(2025, 7, 1), date(2025, 8, 11), 0.030),  # end is 11 Aug exclusive so we include 10 Aug
]

# Transactions (date, amount), amount positive for deposit, negative for withdrawal
transactions = [
    (date(2023, 12, 15), 505),
    (date(2024, 3, 28), 1000),
    (date(2024, 5, 25), 1000),
    (date(2024, 6, 24), 3000),
    (date(2024, 7, 25), 1000),
    (date(2024, 10, 4), 3000),
    (date(2024, 10, 26), 1000),
    (date(2024, 11, 26), 1000),
    (date(2024, 12, 18), 1000),
    (date(2025, 2, 2), -11000),
    (date(2025, 2, 4), -1500),
    (date(2025, 2, 9), 5000),
    (date(2025, 2, 10), 4000),
    (date(2025, 2, 11), 1800),
    (date(2025, 7, 2), 484.23),
    (date(2025, 8, 7), 1000),
]

# Convert transactions into dict for quick lookup
tx_by_date = {}
for d, amt in transactions:
    tx_by_date.setdefault(d, []).append(amt)

# Helper to get rate for a given date
def get_rate(current_date):
    for start, end, rate in rate_periods:
        if start <= current_date < end:
            return rate
    return None

start_date = date(2023, 12, 15)
end_date = date(2025, 8, 10)

balance = 0.0
monthly_interest_sum = 0.0
results = []
total_interest = 0.0

current_date = start_date
current_month = current_date.month
current_year = current_date.year

while current_date <= end_date:
    # Apply any transaction from previous day (since changes affect from next day)
    if current_date in tx_by_date:
        for amt in tx_by_date[current_date]:
            balance += amt

    # Get daily rate
    annual_rate = get_rate(current_date)
    daily_rate = annual_rate / 365

    # Interest for today
    interest_today = balance * daily_rate
    monthly_interest_sum += interest_today

    # Move to next day
    next_date = current_date + timedelta(days=1)

    # Month-end check
    if next_date.month != current_month or next_date > end_date:
        balance += monthly_interest_sum
        results.append({
            "year": current_year,
            "month": current_month,
            "end_balance": round(balance, 2),
            "interest_earned": round(monthly_interest_sum, 2)
        })
        total_interest += monthly_interest_sum
        monthly_interest_sum = 0.0
        current_month = next_date.month
        current_year = next_date.year

    current_date = next_date

results, round(total_interest, 2)

for result in results:
    print(result)
print(f"Total interest earned: SGD {total_interest:.2f}")