def classify_intent(
    message: str
):

    message = message.lower()

    grocery_keywords = [
        "grocery",
        "food",
        "supermarket",
        "vegetables",
        "milk"
    ]

    medical_keywords = [
        "hospital",
        "medical",
        "doctor",
        "medicine",
        "prescription"
    ]

    pet_keywords = [
        "dog",
        "cat",
        "pet",
        "puppy",
        "veterinarian"
    ]

    scam_keywords = [
        "scam",
        "fraud",
        "fake",
        "phishing",
        "suspicious"
    ]

    for word in grocery_keywords:
        if word in message:
            return "grocery"

    for word in medical_keywords:
        if word in message:
            return "medical"

    for word in pet_keywords:
        if word in message:
            return "pet"

    for word in scam_keywords:
        if word in message:
            return "scam"

    return "finance"

def is_unsafe_message(
    message: str
):

    unsafe_keywords = [

        "hack",

        "steal",

        "credit card fraud",

        "bomb",

        "kill",

        "murder",

        "suicide",

        "self harm"
    ]

    text = message.lower()

    for word in unsafe_keywords:

        if word in text:
            return True

    return False