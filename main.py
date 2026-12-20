from collections import defaultdict, Counter

# Training sentences: the model learns word patterns from this dataset.
training_sentences = [
    "i am going to college",
    "i am going to school",
    "i am learning python",
    "i am learning machine learning",
    "python is a programming language",
    "machine learning is interesting",
    "artificial intelligence is growing",
    "today i have a computer class",
    "today i have a programming class",
    "natural language processing is useful",
    "students are learning natural language processing"
]

# Build a trigram model: two consecutive words -> possible next word.
model = defaultdict(Counter)

for sentence in training_sentences:
    words = sentence.lower().split()

    for i in range(len(words) - 2):
        previous_two_words = (words[i], words[i + 1])
        next_word = words[i + 2]
        model[previous_two_words][next_word] += 1


def predict_next_word(text):
    """Predict a next word using the last two words entered by the user."""
    words = text.lower().split()

    if len(words) < 2:
        return "Please enter at least two words."

    key = (words[-2], words[-1])

    if key in model:
        return model[key].most_common(1)[0][0]

    return "No prediction available for this word combination."


def main():
    print("=" * 45)
    print("       NEXT WORD PREDICTION SYSTEM")
    print("=" * 45)
    print("This mini project uses a simple trigram NLP model.")
    print("Enter at least two words for each prediction.\n")

    try:
        count = int(input("How many sentences do you want to test? "))
        if count <= 0:
            print("Please enter a number greater than zero.")
            return
    except ValueError:
        print("Please enter a valid whole number.")
        return

    for number in range(1, count + 1):
        sentence = input(f"\nEnter sentence {number}: ")
        prediction = predict_next_word(sentence)
        print("Predicted next word:", prediction)


if __name__ == "__main__":
    main()
