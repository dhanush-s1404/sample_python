try:
    num = int(input("enter a number :"))

    result = 10 / num

except ValueError:
    print("invalid input")

except ZeroDivisionError:
    print("number should not be zero")

else:
    print("result:",result)

finally:
    print("program has been excuted succesfully")
