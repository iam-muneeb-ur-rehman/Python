"""Simple interest on a deposit."""

principal, rate, years = 50_000, 8, 3
interest = principal * rate * years / 100

print(f"Interest: {interest:,.0f}")
print(f"Total:    {principal + interest:,.0f}")
