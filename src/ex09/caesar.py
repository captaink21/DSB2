import sys

def caesar(text, shift, mode):

    shift = shift % 26
    result = []
    for ch in text:
        if not ch.isalpha():
            result.append(ch)
            continue

        if not ch.isascii():
            raise Exception("The script does not support your language yet.")

        base = ord('A') if ch.isupper() else ord('a')
        pos = ord(ch) - base

        if mode == "encode":
            new_ch = chr((pos + shift) % 26 + base)
        else:
            new_ch = chr((pos - shift) % 26 + base)
        result.append(new_ch)

    return ''.join(result)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise Exception("Invalid number of arguments")

    mode = sys.argv[1]
    if mode not in ("encode", "decode"):
        raise Exception("Mode must be 'encode' or 'decode'")

    text = sys.argv[2]
    try:
        shift = int(sys.argv[3])
    except ValueError:
        raise Exception("Shift must be an integer")

    print(caesar(text, shift, mode))
