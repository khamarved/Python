#<p>Add a 'Top word' line to 'fest_feedback.py' that loops through `word_freq.items()` and prints the most frequent word and its count, ignoring the stop words in your list `['the', 'and', 'was', 'a', 'is', 'to']`. For a tie, keep the first word found. Constraint: Do not use `max()`; track the highest count with a variable.</p>
#Ans)

feedback = """
the college fest was amazing and the decorations were beautiful
the music performance was energetic and the dance competition was exciting
the food stalls offered delicious snacks and refreshing drinks for everyone
the volunteers were friendly and helped visitors throughout the entire event
the games were entertaining and the cultural programs made the celebration memorable
the music was amazing and the food was delicious
"""

char_freq = {}

for ch in feedback:
    if ch.isalpha():
        if ch in char_freq:
            char_freq[ch] += 1
        else:
            char_freq[ch] = 1


print("========== CHARACTER FREQUENCY ==========")

for letter in sorted(char_freq):
    print(letter, ":", char_freq[letter])

clean_feedback = feedback

for punctuation in [".", ",", "!", "?"]:
    clean_feedback = clean_feedback.replace(punctuation, "")

words = clean_feedback.split()

word_freq = {}

for word in words:
    if word in word_freq:
        word_freq[word] += 1
    else:
        word_freq[word] = 1

print("\n========== REPEATED WORDS ==========")

for word, count in sorted(word_freq.items()):
    if count >= 2:
        print(word, ":", count)


stop_words = ['the', 'and', 'was', 'a', 'is', 'to']

top_word = None
highest_count = 0

for word, count in word_freq.items():

    if word not in stop_words:
        if count > highest_count:
            highest_count = count
            top_word = word


print("\nTop word:", top_word, "-", highest_count)
