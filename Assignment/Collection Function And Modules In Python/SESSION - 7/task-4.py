#<p>Finish 'fest_feedback.py' by wrapping the word counting in a function `analyse(text)` that prints total words, unique words and the top word for any text the user types with `input()`. Print 'No words found' for empty text. Test with an empty text, 'Great food, great music, great crowd!' (top word: great, 3 times) and one comment of your own. Paste the outputs as a comment at the end of the file.</p>
#Ans)

def analyse(text):

    clean_text = text.lower()

    for punctuation in [".", ",", "!", "?"]:
        clean_text = clean_text.replace(punctuation, "")

    words = clean_text.split()

    if len(words) == 0:
        print("No words found")
        return

    word_freq = {}

    for word in words:
        if word in word_freq:
            word_freq[word] += 1
        else:
            word_freq[word] = 1
    total_words = len(words)
    unique_words = len(word_freq)
    stop_words = ['the', 'and', 'was', 'a', 'is', 'to']

    top_word = None
    highest_count = 0

    for word, count in word_freq.items():

        if word not in stop_words:
            if count > highest_count:
                highest_count = count
                top_word = word

    print("Total words:", total_words)
    print("Unique words:", unique_words)

    if top_word is not None:
        print("Top word:", top_word, "-", highest_count, "times")
    else:
        print("No top word found")

feedback = input("Enter your feedback: ")

analyse(feedback)
