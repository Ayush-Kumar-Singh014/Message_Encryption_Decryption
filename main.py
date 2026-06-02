import random
import string

while True:
    user_input = input(
        "Do you want to write the message or decode the message: "
    ).capitalize()

    if user_input in ["Write", "Decode"]:
        break

    print("Invalid option! Please choose Write or Decode")

# Encoding of message!
if user_input == "Write":
    message = input("Enter your message: ").split()
    encoded_message = ""
    for word in message:
        if len(word) <= 6:
            random_letter = "".join(random.choices(string.ascii_lowercase, k=3))
            encoding_message = random_letter + word[1:]
            encoding_message += word[0] + encoding_message[0] + " "
            encoded_message += encoding_message
        else:
            encoding_message = "".join(random.choices(string.ascii_lowercase, k=3))
            encoding_message = (
                encoding_message
                + word[1:5]
                + word[0]
                + encoding_message[0]
                + word[5:]
                + word[0]
                + encoding_message[0]
                + " "
            )
            encoded_message += encoding_message
    print(f"\n{encoded_message}")

# Decoding the message!
else:
    message = input("Enter your message to decode: ").split()
    decoded_message = ""
    for word in message:
        if len(word) <= 10:
            decoding_message = word[3:-2]
            decoding_message = word[-2] + decoding_message
            decoded_message += decoding_message + " "
        else:
            decoding_message = word[3:7] + word[9:-2]
            decoding_message = word[-2] + decoding_message
            decoded_message += decoding_message + " "
    print(f"\n{decoded_message}")
