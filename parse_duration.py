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



assert parse_duration("1500ms") == 1500
assert parse_duration("2s") == 2000
assert parse_duration("1.5s") == 1500
assert parse_duration("  300ms  ") == 300
assert parse_duration("0ms") == 0


for bad in ["1_000ms", "2.5ms", "ms", "5", "-3s", "2 seconds",'1e3ms']:
    try:
        parse_duration(bad)
        assert False, f"should have raised for {bad!r}"
    except ValueError:
        pass

# # Bonus: combine with yesterday's work
# # assert speed_label(parse_duration("2s")) == "ok"

print("ALL PASS")

