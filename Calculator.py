# 2.1 კალკულატორი

import math

# კალკულატორის ფუნქციები
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("ნულზე გაყოფა შეუძლებელია!")
    return a / b

def power(a, b):
    return a ** b

def modulo(a, b):
    if b == 0:
        raise ZeroDivisionError("ნულზე გაყოფა შეუძლებელია!")
    return a % b

def square_root(a):
    if a < 0:
        raise ValueError("უარყოფითი რიცხვიდან ფესვი შეუძლებელია!")
    return math.sqrt(a)

# ციფრის ვალიდაციის ფუნქცია
def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print(" არარიცხობრივი სიმბოლო მიუღებელია.")

# ოპერაციის არჩევის ფუნქცია
def get_operation():
    print("\nხელმისაწვდომი ოპერაციები:")
    print("  1. დამატება (+)")
    print("  2. გამოკლება (-)")
    print("  3. გამრავლება (*)")
    print("  4. გაყოფა (/)")
    print("  5. ხარისხი (^)")
    print("  6. ნაშთი (%)")
    print("  7. კვადრატული ფესვი (√)")
    
    operations_map = {
        '1': '+',
        '2': '-',
        '3': '*',
        '4': '/',
        '5': '^',
        '6': '%',
        '7': '√'
    }
    
    while True:
        choice = input("\nშეიყვანეთ ოპერაციის ნომერი: ")
        
        if choice == '1':
            return '+'
        elif choice == '2':
            return '-'
        elif choice == '3':
            return '*'
        elif choice == '4':
            return '/'
        elif choice == '5':
            return '^'
        elif choice == '6':
            return '%'
        elif choice == '7':
            return '√'
        else:
            print(" არასწორი არჩევანი. გთხოვთ აირჩიოთ 1-დან 7-მდე.")

# კალკულატორის ფუნქცია
def calculator():
    print("    კალკულატორი ")
    
    
    while True:
    
        
         # კვადრატული ფესვისთვის მხოლოდ ერთი რიცხვის მიღება
        operation = get_operation()
        
        if operation == '√':
            num1 = get_number("შეიყვანეთ რიცხვი: ")
            try:
                result = square_root(num1)
                calculation = f"√{num1} = {result}"
                print(f"\n შედეგი: {result}")
            except ValueError as e:
                print(f"\n შეცდომა: {e}")
                continue
        else:
        
            num1 = get_number("შეიყვანეთ პირველი რიცხვი: ")
            num2 = get_number("შეიყვანეთ მეორე რიცხვი: ")
            
            
            operations_dict = {
                '+': add,
                '-': subtract,
                '*': multiply,
                '/': divide,
                '^': power,
                '%': modulo
            }
            
            # შედეგის გამოთვლა
            try:
                result = operations_dict[operation](num1, num2)
                calculation = f"{num1} {operation} {num2} = {result}"
                print(f"\n შედეგი: {result}")
            except (ZeroDivisionError, ValueError) as e:
                print(f"\n შეცდომა: {e}")
                continue

        
        # კითხვა გაგრძელებაზე
        continue_calc = input("\nგსურთ სხვა გამოთვლა? (კი/არა): ").lower()
        if continue_calc not in ['კი', 'k', 'yes', 'y']:
            print("\n" + "=" * 50)
            print("   გმადლობთ გამოყენებისთვის! 👋")
            print("=" * 50)
            break

# კალკულატორის გაშვება მხოლოდ მაშინ როცა ფაილი პირდაპირი გზით არის გაშვებული
if __name__ == "__main__":
    calculator()