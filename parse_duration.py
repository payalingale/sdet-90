def parse_duration(text:str)  :
    clean_text = text.lower().strip()
    if (clean_text.endswith('ms')) :
        number = clean_text.removesuffix('ms')
        if not number.isdigit():
            raise ValueError(f"invalid duration: {text!r}")
    elif( clean_text.endswith('s')):
        number = clean_text.removesuffix('s')
        if not number.replace(".", "", 1).isdigit():
            raise ValueError(f"invalid duration: {text!r}")
        number = (float(number)*1000)
        if not number.is_integer():
            raise ValueError('Not an integer')
    else:
        raise ValueError('no valid unit')
    number = int(float(number))
    return number

