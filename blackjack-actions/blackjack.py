RANK_VALUES = {
    "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9, "10": 10,
    "J": 10, "Q": 10, "K": 10, "A": 11,
}


def hand_value(cards):
    total = sum(RANK_VALUES[card] for card in cards)
    aces = cards.count("A")
    while total > 21 and aces > 0:
        total -= 10
        aces -= 1
    return total


def parse_state(text):
    hand_str, dealer_upcard, flag = [part.strip() for part in text.split("|")]
    hand = [rank.strip() for rank in hand_str.split(",")]
    is_first = (flag == "first")
    return {
        "hand": hand,
        "dealer_upcard": dealer_upcard,
        "is_first": is_first,
    }


def generate_actions(state):
    # raise NotImplementedError("This function is not implemented yet.")

    actions = ["hit", "stand"]
    hand = state["hand"]
    dealer_upcard = state["dealer_upcard"]
    is_first = state["is_first"]

    if is_first:
        actions.append("double")
        actions.append("surrender")

        if len(hand) == 2 and hand[0] == hand[1]:
            actions.append("split")
        if dealer_upcard == "A":
            actions.append("insurance")

    return actions


def apply_action(state, action, next_card=None):
    # raise NotImplementedError("This function is not implemented yet.")
    hand = state["hand"]
    dealer_upcard = state["dealer_upcard"]
    is_first = state["is_first"]

# Stand: return the hand unchanged
    if action == "stand":
        return {
            "hand": hand,
            "dealer_upcard": dealer_upcard,
            "is_first": False,
            "stood": True,
            "total": hand_value(hand),
            "busted": hand_value(hand) > 21,
        }

# TODO: Penny "hit" here
    # Hit: add the next card to the hand
    elif action == "hit":
        if next_card is None:
            raise ValueError("next_card must be provided for hit action")
        new_hand = hand + [next_card]
        return {
            "hand": new_hand,
            "dealer_upcard": dealer_upcard,
            "is_first": False,
            "total": hand_value(new_hand),
            "busted": hand_value(new_hand) > 21,
        }


# TODO: Noguthula "double" here
    # Double: double the bet, add one card, then stand
    elif action == "double":
        if not is_first:
            raise ValueError("Double is only allowed on the first decision")
        if next_card is None:
            raise ValueError("next_card must be provided for double action")
        new_hand = hand + [next_card]
        return {
            "hand": new_hand,
            "dealer_upcard": dealer_upcard,
            "is_first": False,
            "doubled": True,
            "total": hand_value(new_hand),
            "busted": hand_value(new_hand) > 21,
        }

# TODO: Penny "surrender" here
    # Surrender: forfeit half the bet, end the hand
    elif action == "surrender":
        if not is_first:
            raise ValueError("Surrender is only allowed on the first decision")
        return {
            "hand": hand,
            "dealer_upcard": dealer_upcard,
            "is_first": False,
            "surrendered": True,
            "total": hand_value(hand),
            "busted": hand_value(hand) > 21,
        }

# Split --- split the hand into two, each with one of the original cards
    elif action == "split":
        if not is_first:
            raise ValueError("Split is only allowed on the first decision")
        if len(hand) != 2 or hand[0] != hand[1]:
            raise ValueError("Split requires a pair")
        return (
            {"hand": [hand[0]], "dealer_upcard": dealer_upcard, "is_first": True, "total": RANK_VALUES[hand[0]], "busted": False},
            {"hand": [hand[1]], "dealer_upcard": dealer_upcard, "is_first": True, "total": RANK_VALUES[hand[1]], "busted": False},
        )

# TODO: Puseletso "insurance" here
    # Insurance: only relevant for the dealer's turn, but included for completeness
    elif action == "insurance":
        if not is_first or dealer_upcard != "A":
            raise ValueError("Insurance is only allowed on the first decision when dealer shows an Ace")
        return {
            "hand": hand,
            "dealer_upcard": dealer_upcard,
            "is_first": False,
            "insured": True,
            "total": hand_value(hand),
            "busted": hand_value(hand) > 21,
        }

    else:
        raise ValueError(f"Unknown action: {action}")