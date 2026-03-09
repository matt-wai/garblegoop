# 🫠 GarbleGoop

> *Feed it words. Get back chaos.*

A text garbling Swiss army knife with 17 garble modes, chainable transformations, and an interactive terminal UI. Because sometimes your text is just too legible.

```
   ██████╗  █████╗ ██████╗ ██████╗ ██╗     ███████╗
  ██╔════╝ ██╔══██╗██╔══██╗██╔══██╗██║     ██╔════╝
  ██║  ███╗███████║██████╔╝██████╔╝██║     █████╗
  ╚██████╔╝██║  ██║██║  ██║██████╔╝███████╗███████╗
   ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝ ╚══════╝╚══════╝
   ██████╗  ██████╗  ██████╗ ██████╗
  ██╔════╝ ██╔═══██╗██╔═══██╗██╔══██╗
  ╚██████╔╝╚██████╔╝╚██████╔╝██║
   ╚═════╝  ╚═════╝  ╚═════╝ ╚═╝
```

## Garble Modes

| Mode | What it does | Example |
|------|-------------|---------|
| `sarcasm` | aLtErNaTiNg CaSe | `hElLo WoRlD` |
| `uwu` | UwU-ify nyaa~ | `hewwo wowwd uwu` |
| `zalgo` | Ḩ̴̛e̷ ̵c̶o̴m̷e̶s̵ | `h̸̢e̵l̶l̴o̷` |
| `pig-latin` | Pig Latin | `ellohay orldway` |
| `leet` | 1337 sp34k | `h3||0 w0r|d` |
| `drunk` | Drunkkk typpinng | `helllo worrld *hic*` |
| `emoji` | Words → emoji | `👋 🌍` |
| `morse` | Morse code | `.... . .-.. .-.. ---` |
| `reverse` | Backwards | `dlrow olleh` |
| `scramble` | Cambridge effect | `hlelo wlord` |
| `vaporwave` | Ａ Ｅ Ｓ Ｔ Ｈ Ｅ Ｔ Ｉ Ｃ | `ｈ ｅ ｌ ｌ ｏ` |
| `pirate` | Arrr matey! | `ahoy ye scurvy dog!` |
| `baby` | Goo goo | `hewwo wowwd *giggles*` |
| `owo` | Full owo + kaomoji | `hewwo (ᵘʷᵘ)` |
| `rot13` | ROT13 cipher | `uryyb jbeyq` |
| `void` | T░h▒e▓ v█o░i▒d | `h░e▒l▓l█o` |
| `shakespeare` | Forsooth! | `Hark! Thou art...` |

## Install

```bash
pip install .
# or
uv pip install .
```

## Usage

### CLI Mode

```bash
# Single mode
garblegoop sarcasm "hello world"

# Pipe from stdin
echo "hello world" | garblegoop uwu

# Chain modes together
garblegoop sarcasm "hello world" --chain sarcasm,uwu,zalgo

# Random mode (surprise me)
garblegoop random "hello world"

# Maximum chaos (2-4 random modes stacked)
garblegoop chaos "hello world"

# Control zalgo intensity
garblegoop zalgo "the void awaits" --intensity 12

# List all modes
garblegoop --list
```

### Interactive Mode

```bash
garblegoop -i
# or just
garblegoop
```

Then follow the prompts - pick a mode, enter text, get chaos.

### Short alias

```bash
gg sarcasm "I love meetings"
```

## Examples

```bash
$ garblegoop sarcasm "I think this meeting could have been an email"
i ThInK tHiS mEeTiNg CoUlD hAvE bEeN aN eMaIl

$ garblegoop uwu "I love programming so much"
I wuv pwogwamming so much uwu

$ garblegoop pirate "Let's go get some food and drinks"
Let's go get some grub and grog Arrr!

$ echo "help me" | garblegoop chaos
(chain: zalgo → drunk → sarcasm)
h̵̨̛E̸l̶L̴l̵P̸ ̷m̴M̶e̷E̸ *hic*
```

## License

WTFPL - Do What The F*** You Want To Public License
