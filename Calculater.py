def add(n1, n2):
    return n1 + n2
def subtract(n1 , n2):
    return n1 - n2
def multiply(n1 , n2):
    return n1 * n2
def divide(n1 , n2):
    return n1/n2

functions={
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}
def calculator():
    should_accumulate =True
    first_number = float(input("What is your first number?:  "))
    while should_accumulate:
        operation_to_perform=input("Which operations do you want to perform? \n + , - ,* , / :\n")
        second_number=float(input("What is your next number?:  "))


        result=(functions[operation_to_perform](first_number, second_number))
        print(f"{first_number} {operation_to_perform} {second_number}= {result}")

        new_performance=input(f"Type 'y' for continue with {result} OR Type 'n' to start new calculation OR type 'q' to quit: ")
        if new_performance == "y":
            first_number=result
        if new_performance == "n":
            should_accumulate = False
            print("\n" * 20)
            calculator()
        if new_performance == "q":
            should_accumulate = False
            print("Thank you for using our calculator")

calculator()