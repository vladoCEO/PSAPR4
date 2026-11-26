letters = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'


def letter_freq(path):
    with open(path, encoding='utf-8') as f:
        text = f.read().lower()
    count = {c: 0 for c in letters}
    for ch in text:
        if ch in count:
            count[ch] += 1
    total = sum(count.values())
    return {c: count[c] / total for c in count}


if __name__ == '__main__':
    print(letter_freq('zadanie3.1.txt'))
