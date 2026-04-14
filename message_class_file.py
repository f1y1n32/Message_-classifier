Positive_words = ["happy", "joyful", "excited", "content", "grateful"]
Negative_words = ["sad", "angry", "frustrated", "disappointed", "anxious"]
print("Positive words:", Positive_words)
print("Negative words:", Negative_words)
usermesssage = input("Enter a word to check if it's positive or negative: ").lower()

Positive_words_count = 0
Negative_words_count = 0
 
for word in usermesssage.split():
    if word in Positive_words:
        Positive_words_count += 1
    elif word in Negative_words:
        Negative_words_count += 1

if Positive_words_count > Negative_words_count:
    print("The message is positive.")
elif Negative_words_count > Positive_words_count:
    print("The message is negative.")
else:
    print("The message is neutral.")