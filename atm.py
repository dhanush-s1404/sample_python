class InsufficientBalanceError(Exception):
    pass


class InvalidAmountError(Exception):
    pass


balance = 5000

try:
    amount = float(input("Enter withdrawal amount: ₹"))

    if amount <= 0:
        raise InvalidAmountError(
            "Amount must be greater than zero"
        )

    if amount > balance:
        raise InsufficientBalanceError(
            "Insufficient balance"
        )

    balance -= amount

except ValueError:
    print("Please enter a valid number")

except InvalidAmountError as e:
    print("Invalid Amount:", e)

except InsufficientBalanceError as e:
    print("Transaction Failed:", e)

else:
    print("Transaction Successful")
    print(f"Remaining Balance: ₹{balance}")

finally:
    print("Thank you for using our ATM")