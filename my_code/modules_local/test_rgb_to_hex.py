from modules_local.colour_management import rgb_to_hex

def test_rgb_to_hex():
    """Is the function working correctly?"""
    rgb_number = rgb_to_hex(205, 92, 92)
    assert rgb_number == "#CD5C5C"