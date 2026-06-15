def reverse_words(sentence):
    words = sentence.split()
    reversed_sentence = " ".join(reversed(words))
    return reversed_sentence

if __name__ == "__main__":
    sentence = "have a nice day"
    print(f"Original: {sentence}")
    print(f"Reversed: {reverse_words(sentence)}")
