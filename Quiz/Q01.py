user_input = float(input("Enter your total bill:"))
if user_input > 100:
    
    countdown = 3
    while countdown > 0:
        print("processing payment....")
        countdown -= 1
        print("payment completed")