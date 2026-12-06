
# ------------------------------------------------------------
# 1. ZERO-SHOT PROMPT
# ------------------------------------------------------------

ZERO_SHOT_PROMPT = """Classify the following email as Work, Personal, or Spam:

"Don't forget the team meeting at 2 PM. Please bring your project updates."

Expected output: Work"""

# ------------------------------------------------------------
# 2. FEW-SHOT PROMPT
# ------------------------------------------------------------

FEW_SHOT_PROMPT = """Classify each email into one of the following categories: Work, Personal, or Spam.

Email: "Dinner at 8 tonight? I'll bring the wine."

Category: Personal

Email: "You have won a free iPhone! Click here to claim your prize."

Category: Spam

Email: "The Q2 financial report is due by end of day tomorrow."

Category: Work

Email: "Are you free for lunch this weekend?"

Category: Personal"""

# ------------------------------------------------------------
# Display
# ------------------------------------------------------------

if __name__ == "__main__":
    print("=" * 60)
    print("1. ZERO-SHOT PROMPT – Email Classification")
    print("=" * 60)
    print()
    print(ZERO_SHOT_PROMPT)
    print()
    print("=" * 60)
    print("2. FEW-SHOT PROMPT – Email Classification")
    print("=" * 60)
    print()
    print(FEW_SHOT_PROMPT)