import re
from collections import Counter
try:
    with open("input.txt", "r") as file:
        content = file.read()
        print("Total Characters:", len(content))
        words = content.split()
        print("Total Words:", len(words))
        six_letter_words = []
        for word in words:
            letters_only = re.sub(r'[^a-zA-Z]', '', word)
            if len(letters_only) ==6:
                six_letter_words.append(letters_only)
            else:
                continue
        print("Words of Exactly Six Letters:", six_letter_words)
        final_words = []
        s_words = re.findall(r'\bs[a-zA-Z-]{3,}\b', content, re.IGNORECASE)
        unique_s_words = dict.fromkeys(w.lower() for w in s_words)
        print("Words Starting with 's':")
        for w in unique_s_words:
            final_words.append(w)
        print(final_words)
        largest = re.findall(r'\b[a-zA-Z]+\b', content)
        largest_word = max(largest, key=len) if largest else ''
        print("Largest Word:", largest_word)
        most_used_word = Counter(words)
        if most_used_word:
            most_common_word = most_used_word.most_common(1)[0][0]
            print("Most Frequent Word:", most_common_word)
        else:
            print("No words found.")
        numbers_only = re.sub(r'[^0-9]', '', content)
        if numbers_only:
            total = sum(int(digit) for digit in numbers_only)
            print(f'Sum of Numbers: {total}')
        else:
            print('No numbers found to sum.')
except FileNotFoundError:
    print("File not found.")

