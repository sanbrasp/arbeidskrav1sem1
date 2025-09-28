from base64 import b16encode

def rgb_to_hex(r, g, b):
    try:
        # Convert to integers
        r = int(r)
        g = int(g)
        b = int(b)

        # Validate RGB range
        if not all(0 <= val <= 255 for val in (r, g, b)):
            raise ValueError("RGB values must be between 0 and 255")

        # Convert to hex
        rgb_triplet = bytes((r, g, b))
        hex_code = b'#' + b16encode(rgb_triplet)
        print("Hex code:", hex_code.decode())
        return hex_code.decode()

    except ValueError:
        print("Invalid input, please enter numbers between 0 and 255")
        return None

if __name__ == "__main__":# Had to add this in order to run pytest.
    rgb_input1 = input("Enter first RGB value (ex: 205): ")
    rgb_input2 = input("Enter second RGB value (ex: 92): ")
    rgb_input3 = input("Enter third RGB value (ex: 92): ")
    print(f"Hex code: {hex_code}")