import random

subjects = [
    "Virat Kohli",
    "MS Dhoni",
    "Modi Ji",
    "Pappu",
    "Elon Musk",
    "Me",
    "A Flying Cow",
    "ChatGPT",
    "A Lazy Coder",
    "Kangana Ranaut",
    "Baba Ramdev"
]

actions = [
    "will eat 100 samosas",
    "is singing in the rain",
    "will win IPL alone",
    "is coding in sleep",
    "started a dance class",
    "is now a rapper",
    "is buying Twitter again",
    "challenged NASA to gully cricket",
    "became invisible",
    "is teaching yoga to aliens"
]

places = [
    "at Ranchi",
    "on the moon",
    "inside Parliament",
    "in a haunted house",
    "during a wedding",
    "at India Gate",
    "in a secret bunker",
    "in your dreams",
    "at a pani puri stall",
    "on a moving train"
]

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place = random.choice(places)

    headline = f"🛑 Breaking News: {subject} {action} {place}!"
    print("\n" + headline)

    user_input = input("\nDo you want another headline? (yes/no): ").strip().lower()
    if user_input == "no":
        break
