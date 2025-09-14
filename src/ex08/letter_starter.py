import sys

def letter_starter(email):
    try:
        with open("employees.tsv", "r") as f:
            lines = f.read().splitlines()
    except FileNotFoundError:
        sys.exit("Error: employees.tsv not found.")

    for line in lines[1:]:
        name, surname, emp_email = line.split("\t")
        if emp_email == email:
            print(f"Dear {name}, welcome to our team! We are sure that it will be a pleasure to work with you. That’s a precondition for the professionals that our company hires.")
            return

    print("Error")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("error")
    letter_starter(sys.argv[1])
