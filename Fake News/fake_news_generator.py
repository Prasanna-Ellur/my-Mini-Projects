import random
indian_actors = [
    "Shah Rukh Khan",      # Hindi
    "Ranbir Kapoor",       # Hindi
    "Prabhas",             # Telugu
    "Allu Arjun",          # Telugu
    "Rajinikanth",         # Tamil
    "Vijay",               # Tamil
    "Darshan",             # Kannada
    "Yash",                # Kannada
    "Mohanlal",            # Malayalam
    "Dulquer Salmaan",     # Malayalam
    "Prosenjit Chatterjee",# Bengali
    "Dev (Deepak Adhikari)",# Bengali
    "Diljit Dosanjh",      # Punjabi
    "Amrinder Gill",       # Punjabi
    "Swapnil Joshi",       # Marathi
    "Swwapnil Munot"       # Marathi
]

indian_places_and_things = [
    "Taj Mahal", "Qutub Minar", "Hampi", "Charminar",
    "Himalayas", "Sundarbans", "Western Ghats", "Backwaters of Kerala",
    "Varanasi", "Madurai", "Amritsar", "Puri",
    "Bangalore", "Mumbai", "Delhi", "Hyderabad",
    "Biryani", "Masala Dosa", "Butter Chicken", "Gulab Jamun",
    "Saree", "Kurta", "Dhoti", "Sherwani",
    "Zero", "Yoga", "Ayurveda",
    "Diwali", "Holi", "Eid", "Pongal"
]
common_verbs = [
    "run", "jump", "eat", "sleep", "sing", "dance",
    "cry", "laugh", "speak", "shout", "steal", "hide",
    "cook", "drive", "fly", "text", "call", "study",
    "argue", "invent", "build", "break", "paint", "swim",
    "fall", "celebrate", "search", "follow", "hack", "tweet"
]

funny_actions = [
    "Fainted after seeing pani puri price",
    "Started a protest for extra chutney",
    "Danced on the street after exam cancellation",
    "Fought with Alexa for not replying in Hindi",
    "Declared samosa as a national treasure",
    "Arrested for stealing Wi-Fi from neighbour’s cow shed",
    "Opened a chai shop on the moon",
    "Taught yoga to aliens via Zoom",
    "Filed a case against mom for not giving second roti",
    "Invented a time machine to rewatch IPL 2024",
    "Slipped on banana peel during serious debate",
    "Got viral after sneezing in 8D audio",
    "Married a fridge because it never argues",
    "Won election by promising free Maggi in 2 minutes",
    "Named pet dog 'ChatGPT' and it now answers math"
]
emojis = [
    "📰",  # News
    "😂",  # Funny
    "🔥",  # Breaking
    "💥",  # Boom
    "💃",  # Dance
    "🤯",  # Mind blown
    "🍛",  # Indian food
    "🎭",  # Drama
    "📢",  # Announcement
    "🕺",  # Celebration
    "🚨",  # Alert
    "📸",  # Viral
    "🎤",  # Singer / Statement
    "📱",  # Tech
    "🎉",  # Celebration
    "🤳",  # Selfie
    "🛕",  # Temple / Place
    "🧘",  # Yoga
    "🚀",  # Space / Chai on moon 😄
    "🏃",  # Running
    "🥲",  # Funny crying
    "🐄",  # Cow (for Wi-Fi jokes)
    "📞",  # Phone
    "😱",  # Shock
    "👀",  # Look
    "🤣",  # ROFL
    "🧠",  # Genius (e.g., invents time machine)
    "🥳",  # Party
    "🤡",  # Clown news
    "💡",  # Idea
]


while True:
    emoji=random.choice(emojis)
    subject=random.choice(indian_actors)
    verbs=random.choice(common_verbs)
    action=random.choice(funny_actions)
    place=random.choice(indian_places_and_things)
    Meme=input("Do you want a fake news (yes/no) ").lower().strip()
    if Meme=="yes":
        print(f"{emoji} Breaking News {subject} {verbs} {action} {place}" )
    elif Meme=="no":
        print("Thanks for using ")
        break
    else:
        print("Wrong Input , Enter the Choice in yes or no ")
