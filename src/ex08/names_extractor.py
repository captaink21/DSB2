import sys

def names_extractor(input_file):
    with open(input_file, "r") as f:
        emails = f.read().splitlines()

    with open("employees.tsv", "w") as out:
        out.write("Name\tSurname\tEmail\n")
        for email in emails:
            name_surname, domain = email.split("@")
            name, surname = name_surname.split(".")
            name = name.capitalize()
            surname = surname.capitalize()
            out.write(f"{name}\t{surname}\t{email}\n")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("uncorrect name")
    names_extractor(sys.argv[1])
