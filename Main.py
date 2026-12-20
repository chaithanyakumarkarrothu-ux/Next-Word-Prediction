
from collections import defaultdict, Counter

# Training sentences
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

# Create a trigram model
model = defaultdict(Counter)

for sentence in training_sentences:
    words = sentence.lower().split()

    for i in range(len(words) - 2):
        key = (words[i], words[i + 1])
        next_word = words[i + 2]
        model[key][next_word] += 1


# Predict next word
def predict_next_word(text):
    words = text.lower().split()

    if len(words) < 2:
        return "Please enter at least two words."

    key = (words[-2], words[-1])

    if key in model:
        return model[key].most_common(1)[0][0]

    return "No prediction available."


# Main program
print("================================")
print(" NEXT WORD PREDICTION SYSTEM")
print("================================")

try:
    n = int(input("Enter number of sentences: "))

    for i in range(n):
        sentence = input("Enter sentence: ")
        result = predict_next_word(sentence)
        print("Predicted next word:", result)

except ValueError:
    print("Please enter a valid number.")
    
