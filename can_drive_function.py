def can_drive(age: int, has_license: bool, has_insurance: bool):

    if age < 18:
        return False
    if not has_license:
        return False
    if not has_insurance:
        return False
    return True

if __name__ == "__main__":
    age = 18
    has_license = True
    has_insurance = True

    if can_drive(age, has_license, has_insurance):
        print("Możesz prowadzić pojazd.")
    else:
        print("Nie możesz prowadzić pojazdu.")
