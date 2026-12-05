def press(val, button):
    # multiplication
    if '*' in button:
        result = val * int(button[2])
    # division
    elif '/' in button:
        result = int(val/int(button[2]))
    # octal
    elif 'o' in button:
        result = int(oct(val)[2:])
    # char convert
    elif '>' in button:
        result = int(str(val).replace(button[1], button[4]))
    # backspace
    elif 'b' in button:
        result = int(str(val)[:-1] if val > 10 else 0)
    # simple append
    elif button[1].isnumeric():
        result = int(str(val)+button[1])
    # return result if len(str(result)) < 5 else val
    return result if len(str(result)) < 5 else val
