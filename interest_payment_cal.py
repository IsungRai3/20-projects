def main():
    print("*** Interest Payment Calculator ***")
    print("")


    principal = float(input("Enter the principal amount: "))
    apr = float(input("Enter the annual interest rate: "))
    years = int(input("Enter the amount of years: "))


    monthly_interest_rate = apr / 1200
    amount_of_months = years * 12
    monthly_payments = principal * monthly_interest_rate / (1 - (1 + monthly_interest_rate) ** (-amount_of_months))

    print("The monthly payment for this loan is: %.2f" % monthly_payments )

main()