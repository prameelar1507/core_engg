def sort(width, height, length, mass):
    """
    Sorts packages into STANDARD, SPECIAL, or REJECTED stacks.
    
    Args:
        width: Width in cm
        height: Height in cm
        length: Length in cm
        mass: Mass in kg
    
    Returns:
        str: Stack name (STANDARD, SPECIAL, or REJECTED)
    """
    volume = width * height * length
    is_bulky = volume >= 1_000_000 or width >= 150 or height >= 150 or length >= 150
    
    if is_bulky and mass >= 20:
        return "REJECTED"
    elif is_bulky or mass >= 20:
        return "SPECIAL"
    else:
        return "STANDARD"


if __name__ == "__main__":
    import sys
    if len(sys.argv) == 5:
        width, height, length, mass = map(float, sys.argv[1:])
        print(sort(width, height, length, mass))
    else:
        width = float(input("Enter width (cm): "))
        height = float(input("Enter height (cm): "))
        length = float(input("Enter length (cm): "))
        mass = float(input("Enter mass (kg): "))
        print(sort(width, height, length, mass))
