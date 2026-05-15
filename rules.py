from collections import Counter

class Rules:
    def __init__(self):
        rules = {
            "ones": 
                {
                    "points": lambda dice: rule_upper_half(dice, 1),
                    "check": lambda counts: True
                },
            "twos": 
                {
                    "points": lambda dice: rule_upper_half(dice, 2),
                    "check": lambda counts: True
                },
            "threes": 
                {
                    "points": lambda dice: rule_upper_half(dice, 3),
                    "check": lambda counts: True
                },
            "fours": 
                {
                    "points": lambda dice: rule_upper_half(dice, 4),
                    "check": lambda counts: True
                },
            "fives": 
                {
                    "points": lambda dice: rule_upper_half(dice, 5),
                    "check": lambda counts: True
                },
            "sixes": 
                {
                    "points": lambda dice: rule_upper_half(dice, 6),
                    "check": lambda counts: True
                },
            "three_kind": 
                {
                    "points": lambda dice: sum(dice),
                    "check": lambda counts: max(counts.values()) >= 3
                },
            "four_kind": 
                {
                    "points": lambda dice: sum(dice),
                    "check": lambda counts: max(counts.values()) >= 4
                },
            "full_house":  
                {
                    "points": 25,
                    "check": lambda counts: sorted(counts.values()) == [2, 3]
                },
            "small_street":  
                {
                    "points": 30,
                    "check": lambda counts: (
                        {1, 2, 3, 4}.issubset(counts.keys()) or
                        {2, 3, 4, 5}.issubset(counts.keys()) or
                        {3, 4, 5, 6}.issubset(counts.keys())
                    ),
                },
            "large_street":  
                {
                    "points": 40,
                    "check": lambda counts: (
                        set(counts.keys()) == {1, 2, 3, 4, 5} or
                        set(counts.keys()) == {2, 3, 4, 5, 6}
                    )
                },
            "amigo_flush": 
                {
                    "points": 50,
                    "check": lambda counts: max(counts.values()) == 5
                },
            "chance":
                {
                    "points": lambda dice: sum(dice),
                    "check": True
                }
        }
        
def rule_upper_half(dice, number):
    return sum([x for x in dice if x == number])