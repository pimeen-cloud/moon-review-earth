# The Moon's review, written by the only critic who never blinks.

# The verdict: four stars out of five, and the missing star is a complaint
# about the neighbours. The line has to fit in one short review, so the
# script keeps it under 140 characters and says so out loud if it ever grows.
verdict = (
    "Earth gets four out of five stars — the view is gorgeous, "
    "but the neighbours never turn the lights off."
)

# A review this short should be checked, not trusted on vibes alone.
# If it ever grows past the cap, the script should fail loudly instead.
assert len(verdict) <= 140, "review must fit in 140 characters"


def publish():
    """Print the review exactly as written."""
    print(verdict)


if __name__ == "__main__":
    publish()
