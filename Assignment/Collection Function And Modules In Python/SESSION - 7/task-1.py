#<p>Create 'fest_feedback.py' with a string `feedback` of at least 60 lowercase words, made of 5 invented visitor comments about a fictional college fest. Build a dictionary `char_freq` that counts how many times each letter appears, ignoring spaces and punctuation, and print every letter and its count in alphabetical order. Hint: `ch.isalpha()` filters letters; check `if ch in char_freq` before adding one to a count. Constraint: Count with a for loop; do not use `count()`.</p>
#Ans)


feedback = """
the college fest was amazing and the decorations were beautiful
the music performance was energetic and the dance competition was exciting
the food stalls offered delicious snacks and refreshing drinks for everyone
the volunteers were friendly and helped visitors throughout the entire event
the games were entertaining and the cultural programs made the celebration memorable
"""

char_freq = {}

for ch in feedback:

    if ch.isalpha():

        if ch in char_freq:
            char_freq[ch] += 1

        else:
            char_freq[ch] = 1


print("========== FEST FEEDBACK CHARACTER FREQUENCY ==========")

for letter in sorted(char_freq):
    print(letter, ":", char_freq[letter])
