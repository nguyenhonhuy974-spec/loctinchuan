import re

def apply_rules(text: str) -> str:
    text = re.sub(r'(\d+)\s+([a-zA-ZđĐ]+)', r'\1\2', text)
    text = re.sub(r'([a-zA-ZđĐ]+)\s+(\d+)', r'\1\2', text)
    text = re.sub(r'(\d{2})toi(\d{2})', r'\1den\2', text)
    text = re.sub(r'kep', '00den99', text)

    def replace_command(match):
        number, cmd, value = match.group(1), match.group(2), match.group(3)
        num_len = len(number)
        if cmd in ['đ', 'Đ']:
            return f"{number}dau{value}"
        if cmd == 'd':
            return f"{number}dau{value}" if num_len == 2 else f"{number}d{value}"
        if cmd == 'c':
            if num_len == 3: return f"{number}cang{value}"
            if num_len == 2: return f"{number}duoi{value}"
            return f"{number}c{value}"
        if cmd == 'dc':
            return f"{number}dd{value}" if num_len == 2 else f"{number}dc{value}"
        if cmd == 'cuoi':
            if num_len == 2: return f"{number}duoi{value}"
            if num_len == 3: return f"{number}cang{value}"
            return f"{number}cuoi{value}"
        if cmd == 'lo':
            return f"{number}lo{value}"
        return match.group(0)

    pattern = re.compile(r'(\d+)(d|c|dc|lo|cuoi|đ|Đ)(\d+)')
    for _ in range(5):
        text = pattern.sub(replace_command, text)
    return text