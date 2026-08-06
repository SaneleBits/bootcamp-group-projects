RANK_VALUES = {
    "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9, "10": 10,
    "J": 10, "Q": 10, "K": 10, "A": 11,
}


def hand_value(cards):
    total = 0
    for card in cards:
        total += RANK_VALUES[card]
    aces = cards.count("A")
    while total > 21 and aces > 0:
        total -= 10
        aces -= 1
    return total


def parse_state(text):
    hand_str, dealer_upcard, flag = [part.strip() for part in text.split("|")]
    hand = [rank.strip() for rank in hand_str.split(",")]

    return {
        "hand": hand,
        "dealer_upcard": dealer_upcard,
        "first": flag == "first",
    }


def generate_actions(state):
    hand = state["hand"]
    actions = ["hit", "stand"]
    if state["first"]:
        actions.append("double")
        actions.append("surrender")
        # this is only for same rank
        if len(hand) == 2 and hand[0] == hand[1]:
            actions.append("split")
        if state["dealer_upcard"] == "A":
            actions.append("insurance")
    return actions


def hand_results(hand, dealer_upcard, first):
    total = hand_value(hand)
    return{"hand": hand, "dealer_upcard": dealer_upcard, "first": first, "total":total, "busted": total > 21}

def apply_action(state, action, next_card=None):
    if action not in generate_actions(state):
        raise ValueError("Illegal action.")
        
    hand = state ["hand"]
    dealer_upcard = state["dealer_upcard"]
    if action == "hit":
        if next_card is None:
            raise ValueError("Next card required for hit.")

            state["hand"].append(next_card)
            state["first"] =False 

            state["total"] = hand_value(state["hand"])
            state["busted"] = state["total] > 21

            return state

    elif action == "stand":
        state["first"] = False 
        return state 

    elif action == "double":
        if not state["first"]:
            raise ValueError9 = ("Double action can only be taken on the first turn.")
        if next_card is None:
            raise ValueError("Next card must be provided for double action.)
            state["hand"].append(next_card)
            state["first"] = False
            state["total"] = hand_value(state["hand"])
            state["busted"] = state["total"] > 21 
         return state
    
    elif action == "surrender":
        if not state["first"]:
            raise ValueError["surrender action can only be taken on the first turn.")

    elif action == "insurance":
       if not state["first"] or dealer_upcard != "A":
          raise ValueError("insurance is not allowed")
          state["insurance"] = True
          return state
         
    elif action == "split":
      if not state(["first"] or len(hand) != 2 or hand[0] != hand[1]):
         raise ValueError("split is not allowed.")
         return[{
              "hand": [hand[0]], "dealer_upcard": dealer_upcard, "first": True,
              }
              {
              "hand": [hand[1]], "dealer_upcard": dealer_upacard
              "first" True,
              },]
                               
 raise ValueError("unknown action")
