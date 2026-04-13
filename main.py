def sort(width, height, length, mass):
    volume = width * height * length
    
    is_bulky = volume >= 1000000 or width >= 150 or height >= 150 or length >= 150
    is_heavy = mass >= 20
    
    if is_bulky and is_heavy:
        return "REJECTED"
    elif is_bulky or is_heavy:
        return "SPECIAL"
    else:
        return "STANDARD"



# test cases
print(sort(10, 10, 10, 5))        # STANDARD
print(sort(200, 10, 10, 5))       # SPECIAL (bulky)
print(sort(10, 10, 10, 25))       # SPECIAL (heavy)
print(sort(200, 200, 200, 25))    # REJECTED

