import random
subjects = ["shahrukh khan","virat kohli","nirmala sitharaman","a mumbai cop","a group of monkeys"]
actions = ["launches","cancels","dances with","eats","declares waar on"]
places = ["at red fort","in mumbai local train","a plate of samosas","inside parliment","at ganga ghat"]
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place = random.choice(places)

    headline = f"BREAKING: {subject} {action} {place} !"

    print("/n"+ headline)

    user_input = input("/n do you want another headline? (yes/no): ")

    if user_input.lower() == "no":
        break

        print("thanks for using fake news headline generator!`")

