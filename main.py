import os

# Two hours late, one perfect excuse, under 25 words.
#
# Tournament notes, from the comedy-writer and
# one-liner-tournament skills:
# - The message a person fires off to their boss, so it
#   opens with the apology and the ETA, like a real text.
# - Specificity beats generic alarm jokes: the phone
#   updated overnight and moved the alarm to a timezone
#   the sleeper has never visited.
# - The turn blames technology with total confidence,
#   which is exactly how these messages really sound.
# - Relatable, original, tight, one line, punch last.

LINE = (
    "So sorry, my phone updated overnight and moved my alarm "
    "to a timezone I have never visited. There in twenty."
)



# Revision: timezone alarm stays, ETA closes the text.
# Second pass: apology first, like a real boss text.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


main()
