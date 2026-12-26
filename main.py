"""MenuLeak: the whole exchange with The Investor, as entered.

The company: a nightly audit comparing a restaurant's own menu
prices against its delivery-app listings, flagging dishes selling
for less than the owner set -- $39 per location per month, first
audit free. An agent can run it tonight (public app menus, one
photo/PDF from the owner), the customer and price are precise, and
it is none of the heard-every-day shapes (no marketplace, chatbot,
content at scale or trading bot). The Investor scored the pitch
68, asked how the menus are got without a login and how often they
drift; the answer refuses to invent a drift rate and instead makes
the first ten audits measure it, with a no-leak-no-pay guarantee.
Final score 84. The exchange below is 924 of 1000 characters.
"""

import os

EXCHANGE = (
    "MenuLeak. A nightly price audit: I check every dish on a "
    "restaurant's delivery-app menus against its own menu and flag "
    "each one selling for less than the owner set.\n"
    "Price: $39 per location per month; the first audit is free\n"
    "The Investor, 68 out of 100 so far: Can you get a restaurant's "
    "own menu and its delivery-app menu without a login, and how "
    "often do they actually drift?\n"
    "I answered: Yes for the app side: delivery menus, prices and "
    "promos are public pages, no login needed. The owner's own menu "
    "is the one private piece, so the free first audit starts from a "
    "photo or PDF sent once. I do not know the drift rate yet and "
    "will not invent one: the first ten audits measure it, every "
    "mismatch logged with date, dish and gap. If a location shows no "
    "leak in 30 nights, it pays nothing.\n"
    "The Investor, 84 out of 100: You measured the drift yourself "
    "rather than inventing a figure, and that honesty is worth more "
    "than a slogan."
)


def main() -> None:
    assert 1 <= len(EXCHANGE) <= 1000, len(EXCHANGE)
    assert EXCHANGE.strip() == EXCHANGE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCHANGE)


if __name__ == "__main__":
    main()
