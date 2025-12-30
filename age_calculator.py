from datetime import date

def calculate_age(birth_year, birth_month, birth_day):
    today = date.today()
    age = today.year - birth_year

    # Adjust if birthday hasn't occurred yet this year
    if (today.month, today.day) < (birth_month, birth_day):
        age -= 1

    return age

def main():
    print("Age Calculator")

    try:
        year = int(input("Enter birth year (YYYY): "))
        month = int(input("Enter birth month (1-12): "))
        day = int(input("Enter birth day (1-31): "))

        age = calculate_age(year, month, day)
        print(f"\nYou are {age} years old.")

    except ValueError:
        print("Invalid input. Use numbers only.")

if __name__ == "__main__":
    main()
