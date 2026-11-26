from zadanie3 import letter_freq, letters


def print_freq(path):
    freq = letter_freq(path)
    print('а) По алфавиту:')
    for c in sorted(freq, key=letters.index):
        print(f'{c}: {freq[c]:.5f}')
    print('б) По убыванию частоты:')
    for c, v in sorted(freq.items(), key=lambda p: p[1], reverse=True):
        print(f'{c}: {v:.5f}')


for f in ['zadanie3.1.txt', 'zadanie3.2.txt', 'zadanie3.3.txt']:
    print('Файл', f)
    print_freq(f)
    print()
