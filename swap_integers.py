def swap_integers(a, b):
    # In Python, swapping two variables is as simple as tuple unpacking
    a, b = b, a
    return a, b

if __name__ == "__main__":
    x = 10
    y = 20
    print(f"Before swap: x = {x}, y = {y}")
    
    x, y = swap_integers(x, y)
    
    print(f"After swap: x = {x}, y = {y}")
