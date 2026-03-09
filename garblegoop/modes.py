"""All the garble modes. Each takes text in, returns garbled text out."""

from __future__ import annotations

import random
import re
import unicodedata


def sarcasm(text: str) -> str:
    """aLtErNaTiNg CaSe FoR mAxImUm SaRcAsM."""
    result = []
    upper = False
    for ch in text:
        if ch.isalpha():
            result.append(ch.upper() if upper else ch.lower())
            upper = not upper
        else:
            result.append(ch)
    return "".join(result)


def uwu(text: str) -> str:
    """UwU-ify text. Nyaa~"""
    text = re.sub(r'[rl]', 'w', text)
    text = re.sub(r'[RL]', 'W', text)
    text = re.sub(r'n([aeiou])', r'ny\1', text)
    text = re.sub(r'N([aeiou])', r'Ny\1', text)
    text = re.sub(r'N([AEIOU])', r'NY\1', text)
    text = re.sub(r'ove', 'uv', text)
    text = re.sub(r'OVE', 'UV', text)

    suffixes = [" uwu", " owo", " >w<", " ^w^", " nyaa~", " :3", " >///<"]
    sentences = text.split(". ")
    result = []
    for s in sentences:
        if s.strip():
            result.append(s.rstrip(".") + random.choice(suffixes))
    return ". ".join(result)


ZALGO_CHARS_UP = [chr(c) for c in range(0x0300, 0x036F)]
ZALGO_CHARS_MID = [chr(c) for c in range(0x0488, 0x0489 + 1)]
ZALGO_CHARS_DOWN = [chr(c) for c in range(0x0316, 0x0333)]


def zalgo(text: str, intensity: int = 5) -> str:
    """H̸̢̛̻̣̲̩̬̗̮̠͈̱̋̋̿̐̅͌̈́̌̚̚͝e̵ ̶c̴o̷m̶e̷s̸."""
    result = []
    for ch in text:
        if ch.isspace():
            result.append(ch)
            continue
        result.append(ch)
        for _ in range(random.randint(1, intensity)):
            result.append(random.choice(ZALGO_CHARS_UP))
        for _ in range(random.randint(0, intensity // 2)):
            result.append(random.choice(ZALGO_CHARS_MID))
        for _ in range(random.randint(1, intensity)):
            result.append(random.choice(ZALGO_CHARS_DOWN))
    return "".join(result)


def pig_latin(text: str) -> str:
    """Ansformatray exttay intoway igpay atinlay."""
    vowels = set("aeiouAEIOU")

    def convert_word(word: str) -> str:
        if not word.isalpha():
            return word
        if word[0] in vowels:
            return word + "yay"
        for i, ch in enumerate(word):
            if ch in vowels:
                return word[i:] + word[:i] + "ay"
        return word + "ay"

    return re.sub(r'\b(\w+)\b', lambda m: convert_word(m.group()), text)


LEET_MAP = {
    'a': '4', 'e': '3', 'i': '1', 'o': '0', 't': '7',
    's': '5', 'g': '9', 'b': '8', 'l': '|', 'z': '2',
    'A': '4', 'E': '3', 'I': '1', 'O': '0', 'T': '7',
    'S': '5', 'G': '9', 'B': '8', 'L': '|', 'Z': '2',
}


def leet(text: str) -> str:
    """7r4n5f0rm 7o 1337 5p34k."""
    return "".join(LEET_MAP.get(ch, ch) for ch in text)


def drunk(text: str) -> str:
    """Simulatee drunkkk typinggg... *hic*."""
    result = []
    for ch in text:
        if ch.isalpha() and random.random() < 0.15:
            result.append(ch * random.randint(2, 4))
        elif ch == ' ' and random.random() < 0.1:
            result.append(random.choice(["  ", "   ", " "]))
        elif ch.isalpha() and random.random() < 0.08:
            nearby = "qwertyuiopasdfghjklzxcvbnm"
            idx = nearby.find(ch.lower())
            if idx >= 0:
                offset = random.choice([-1, 1])
                new_idx = max(0, min(len(nearby) - 1, idx + offset))
                result.append(nearby[new_idx])
            else:
                result.append(ch)
        else:
            result.append(ch)

    hics = [" *hic*", " ...hic", " *burp*", ""]
    sentences = "".join(result).split(". ")
    return ". ".join(s + random.choice(hics) for s in sentences if s)


EMOJI_MAP = {
    "happy": "😊", "sad": "😢", "love": "❤️", "heart": "❤️",
    "fire": "🔥", "hot": "🔥", "cool": "😎", "sun": "☀️",
    "moon": "🌙", "star": "⭐", "rain": "🌧️", "snow": "❄️",
    "dog": "🐕", "cat": "🐱", "fish": "🐟", "bird": "🐦",
    "tree": "🌳", "flower": "🌸", "water": "💧", "food": "🍕",
    "laugh": "😂", "cry": "😭", "angry": "😡", "think": "🤔",
    "sleep": "😴", "run": "🏃", "walk": "🚶", "car": "🚗",
    "money": "💰", "time": "⏰", "music": "🎵", "book": "📖",
    "phone": "📱", "computer": "💻", "home": "🏠", "work": "💼",
    "yes": "✅", "no": "❌", "ok": "👌", "good": "👍",
    "bad": "👎", "world": "🌍", "rocket": "🚀", "boom": "💥",
    "the": "✨", "and": "➕", "is": "👉", "are": "👉",
    "i": "👁️", "you": "👉🫵", "we": "👥", "they": "👨‍👩‍👧‍👦",
    "not": "🚫", "but": "↩️", "if": "❓", "so": "➡️",
}


def emojify(text: str) -> str:
    """Replace words with emojis where possible, keep the rest."""
    words = text.split()
    result = []
    for word in words:
        clean = word.lower().strip(".,!?;:'\"")
        if clean in EMOJI_MAP:
            result.append(EMOJI_MAP[clean])
        else:
            result.append(word)
    return " ".join(result)


def morse(text: str) -> str:
    """Convert to morse code."""
    morse_map = {
        'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.',
        'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---',
        'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---',
        'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
        'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--',
        'Z': '--..', '0': '-----', '1': '.----', '2': '..---',
        '3': '...--', '4': '....-', '5': '.....', '6': '-....',
        '7': '--...', '8': '---..', '9': '----.',
        ' ': '/', '.': '.-.-.-', ',': '--..--', '?': '..--..',
        '!': '-.-.--', "'": '.----.', '-': '-....-',
    }
    return " ".join(morse_map.get(ch.upper(), ch) for ch in text)


def reverse(text: str) -> str:
    """.sdrawkcab txet esreveR"""
    return text[::-1]


def scramble(text: str) -> str:
    """Scramble middle letters of each word (Cambridge effect)."""
    def scramble_word(word: str) -> str:
        if len(word) <= 3:
            return word
        middle = list(word[1:-1])
        random.shuffle(middle)
        return word[0] + "".join(middle) + word[-1]

    return re.sub(r'\b(\w+)\b', lambda m: scramble_word(m.group()), text)


def vaporwave(text: str) -> str:
    """Ｔ Ｈ Ｉ Ｓ  ａｅｓｔｈｅｔｉｃ."""
    result = []
    for ch in text:
        if ch == ' ':
            result.append('  ')
        elif '!' <= ch <= '~':
            result.append(chr(ord(ch) + 0xFEE0))
        else:
            result.append(ch)
    return " ".join(result)


def pirate(text: str) -> str:
    """Arrr! Translate to pirate speak, ye scurvy dog!"""
    replacements = [
        (r'\bmy\b', "me"), (r'\bMy\b', "Me"),
        (r'\byou\b', "ye"), (r'\bYou\b', "Ye"),
        (r'\byour\b', "yer"), (r'\bYour\b', "Yer"),
        (r'\bis\b', "be"), (r'\bIs\b', "Be"),
        (r'\bare\b', "be"), (r'\bAre\b', "Be"),
        (r'\bwas\b', "were"), (r'\bthe\b', "th'"),
        (r'\bto\b', "t'"), (r'\bfor\b', "fer"),
        (r'\bof\b', "o'"), (r'\bhello\b', "ahoy"),
        (r'\bHello\b', "Ahoy"), (r'\bhi\b', "ahoy"),
        (r'\bfriend\b', "matey"), (r'\bfriends\b', "mateys"),
        (r'\bman\b', "landlubber"), (r'\bwoman\b', "lass"),
        (r'\bsteal\b', "plunder"), (r'\bfight\b', "battle"),
        (r'\bmoney\b', "doubloons"), (r'\bdrink\b', "grog"),
        (r'\bfood\b', "grub"), (r'\byes\b', "aye"),
        (r'\bno\b', "nay"), (r'\bstupid\b', "scurvy"),
    ]
    result = text
    for pattern, replacement in replacements:
        result = re.sub(pattern, replacement, result, flags=re.IGNORECASE)

    suffixes = [" Arrr!", " Yo ho ho!", " Shiver me timbers!", " Yarr!"]
    if random.random() < 0.5:
        result += random.choice(suffixes)
    return result


def baby(text: str) -> str:
    """Talk wike a baby. Goo goo ga ga!"""
    text = re.sub(r'[rl]', 'w', text)
    text = re.sub(r'[RL]', 'W', text)
    text = re.sub(r'th', 'd', text)
    text = re.sub(r'Th', 'D', text)
    text = re.sub(r'TH', 'D', text)
    text = re.sub(r'st', 'th', text)
    text = re.sub(r'St', 'Th', text)

    suffixes = [" goo goo!", " *giggles*", " ga ga!", " *drools*", " hehe!"]
    sentences = text.split(". ")
    result = []
    for s in sentences:
        if s.strip():
            result.append(s + random.choice(suffixes))
    return ". ".join(result)


def owoify(text: str) -> str:
    """Full owo transformation with kaomoji."""
    kaomoji = ["(ᵘʷᵘ)", "( ᵘ ꒳ ᵘ )", "(˶˃ ᵕ ˂˶)", "(*ꈍ◡ꈍ*)", "♡(ˊ͈ ꒳ ˋ͈)", "(⑅˘͈ ᵕ ˘͈)", "✧(。•̀ᴗ-)✧"]
    text = uwu(text)
    words = text.split()
    result = []
    for i, word in enumerate(words):
        result.append(word)
        if random.random() < 0.12:
            result.append(random.choice(kaomoji))
    return " ".join(result)


def rot13(text: str) -> str:
    """Classic ROT13 cipher."""
    result = []
    for ch in text:
        if 'a' <= ch <= 'z':
            result.append(chr((ord(ch) - ord('a') + 13) % 26 + ord('a')))
        elif 'A' <= ch <= 'Z':
            result.append(chr((ord(ch) - ord('A') + 13) % 26 + ord('A')))
        else:
            result.append(ch)
    return "".join(result)


def void(text: str) -> str:
    """T̷̢h̶̡e̴ ̵v̶o̴i̷d̷ ̵s̷p̴e̵a̶k̷s̷."""
    void_chars = "░▒▓█▀▄╌╍╎╏┄┅┆┇┈┉"
    result = []
    for ch in text:
        result.append(ch)
        if random.random() < 0.3:
            result.append(random.choice(void_chars))
    return "".join(result)


def shakespeare(text: str) -> str:
    """Forsooth! Translate to faux-Shakespearean English."""
    replacements = [
        (r'\byou\b', "thou"), (r'\bYou\b', "Thou"),
        (r'\byour\b', "thy"), (r'\bYour\b', "Thy"),
        (r'\bare\b', "art"), (r'\bAre\b', "Art"),
        (r'\bis\b', "'tis"), (r'\byes\b', "aye"),
        (r'\bno\b', "nay"), (r'\bdo\b', "doth"),
        (r'\bwill\b', "shall"), (r'\bWill\b', "Shall"),
        (r'\bwhere\b', "whither"), (r'\bwhy\b', "wherefore"),
        (r'\bvery\b', "most"), (r'\bstop\b', "cease"),
        (r'\blisten\b', "hark"), (r'\bthink\b', "ponder"),
    ]
    result = text
    for pattern, replacement in replacements:
        result = re.sub(pattern, replacement, result, flags=re.IGNORECASE)

    prefixes = ["Forsooth! ", "Hark! ", "Pray tell, ", ""]
    return random.choice(prefixes) + result


ALL_MODES = {
    "sarcasm": (sarcasm, "aLtErNaTiNg CaSe"),
    "uwu": (uwu, "UwU-ify text nyaa~"),
    "zalgo": (zalgo, "H̸̢̛e̵ ̶c̴o̷m̶e̷s̸"),
    "pig-latin": (pig_latin, "Igpay Atinlay"),
    "leet": (leet, "1337 5p34k"),
    "drunk": (drunk, "Druunkk typpinng *hic*"),
    "emoji": (emojify, "Replace words with emoji"),
    "morse": (morse, "... --- ..."),
    "reverse": (reverse, "sdrawkcaB"),
    "scramble": (scramble, "Cmabrigde efffcet"),
    "vaporwave": (vaporwave, "Ａ Ｅ Ｓ Ｔ Ｈ Ｅ Ｔ Ｉ Ｃ"),
    "pirate": (pirate, "Arrr matey!"),
    "baby": (baby, "Goo goo ga ga"),
    "owo": (owoify, "Full owo with kaomoji"),
    "rot13": (rot13, "ROT13 cipher"),
    "void": (void, "T░h▒e▓ v█o░i▒d"),
    "shakespeare": (shakespeare, "Forsooth!"),
}


def garble(text: str, mode: str, **kwargs) -> str:
    """Apply a garble mode to text."""
    if mode not in ALL_MODES:
        raise ValueError(f"Unknown mode: {mode}. Available: {', '.join(ALL_MODES)}")
    func, _ = ALL_MODES[mode]
    return func(text, **kwargs) if mode == "zalgo" else func(text)


def chain_garble(text: str, modes: list[str]) -> str:
    """Apply multiple garble modes in sequence."""
    for mode in modes:
        text = garble(text, mode)
    return text


def random_garble(text: str) -> str:
    """Apply a random garble mode."""
    mode = random.choice(list(ALL_MODES.keys()))
    return garble(text, mode), mode


def chaos_garble(text: str) -> str:
    """Apply 2-4 random garble modes for maximum chaos."""
    n = random.randint(2, 4)
    modes = random.sample(list(ALL_MODES.keys()), n)
    result = chain_garble(text, modes)
    return result, modes
