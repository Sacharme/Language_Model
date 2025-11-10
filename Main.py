from collections import Counter
import random

def bigram_random_text_generation(filename, start_word, length):
    with open(filename, encoding='utf-8') as reader:
        n_gram_counter = Counter()
        successor_map = {}
        window = []

        for line in reader:
            for word in line.split():
                clean_word = word.strip('.;,-“’”:?—‘!()_').lower()
                window.append(clean_word)

                if len(window) == 2:
                    window_tuple = tuple(window)
                    n_gram_counter[window_tuple] += 1

                    prefix = window_tuple[:-1]
                    successor = window_tuple[-1]

                    if prefix in successor_map:
                        successor_map[prefix].append(successor)
                    else:
                        successor_map[prefix] = [successor]

                    window.pop(0)

    current_words = tuple([start_word] * (2 - 1))
    generated_text = list(current_words)

    for _ in range(length):
        if current_words in successor_map:
            next_word = random.choice(successor_map[current_words])
            generated_text.append(next_word)
            current_words = tuple(generated_text[-(2 - 1):])
        else:
            break

    return ' '.join(generated_text)

def ngram_random_text_generation(filename, start_word, n, length):
    with open(filename, encoding='utf-8') as reader:
        n_gram_counter = Counter()
        successor_map = {}
        window = []

        for line in reader:
            for word in line.split():
                clean_word = word.strip('.;,-“’”:?—‘!()_').lower()
                window.append(clean_word)

                if len(window) == n:
                    window_tuple = tuple(window)
                    n_gram_counter[window_tuple] += 1

                    prefix = window_tuple[:-1]
                    successor = window_tuple[-1]

                    if prefix in successor_map:
                        successor_map[prefix].append(successor)
                    else:
                        successor_map[prefix] = [successor]

                    window.pop(0)

    current_words = tuple([start_word] * (n - 1))
    generated_text = list(current_words)

    for _ in range(length):
        if current_words in successor_map:
            next_word = random.choice(successor_map[current_words])
            generated_text.append(next_word)
            current_words = tuple(generated_text[-(n - 1):])
        else:
            break

    return ' '.join(generated_text)

print(bigram_random_text_generation('test', 'la', 50))
print(ngram_random_text_generation('test', 'la', 10, 50))
