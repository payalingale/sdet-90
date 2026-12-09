def parse_duration(text:str)  :
    clean_text = text.strip()
    if clean_text.endswith('ms') :
        clean_text = clean_text.removesuffix('ms')
        clean_text = clean_text*1
    elif( clean_text.endswith('s')):
        clean_text = clean_text.removesuffix('s')
        clean_text = (float(clean_text)*1000)
        print(clean_text)
    else:
        raise ValueError('no valid unit')
    if int(clean_text) < 0:
        raise ValueError('It contains a negative number')          
    return int(clean_text)



assert parse_duration("1500ms") == 1500
assert parse_duration("2s") == 2000
assert parse_duration("1.5s") == 1500
assert parse_duration("  300ms  ") == 300
assert parse_duration("0ms") == 0


for bad in ["abc", "", "ms", "5", "-3s", "2 seconds"]:
    try:
        parse_duration(bad)
        assert False, f"should have raised for {bad!r}"
    except ValueError:
        pass

# # Bonus: combine with yesterday's work
# # assert speed_label(parse_duration("2s")) == "ok"

print("ALL PASS")

