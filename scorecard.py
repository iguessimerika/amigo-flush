
class Scorecard:
    def __init__(self):
        self.sum_all = 0
        self.bonus_reached = False
        self.sum_top = 0
        self.sum_top_bonus = 0
        self.sum_bottom = 0
        self.scorecard = get_scorecard_dict()
        self.bonus = 35
    
    def enter(self, category, number):
        self.scorecard[category] = number
        
    def count_top(self):
        categories = get_top_categories()
        sum = 0
        
        for category in categories:
            sum += self.scorecard[category]
            
        self.sum_top = sum
        
        if self.bonus_reached:
            sum += self.bonus
        
        self.sum_top_bonus = sum
        
        return sum
    
    def count_bottom(self):
        categories = get_bottom_categories()
        sum = 0
        
        for category in categories:
            sum += self.scorecard[category]
        
        self.sum_bottom = sum
        
        return sum
    
    def count_all(self):
        sum = self.sum_top_bonus + self.sum_bottom
        
        self.sum_all = sum
        
        return sum
        
    
    
def get_top_categories():
    return ["ones", "twos", "threes", "fours", "fives", "sixes"]

def get_bottom_categories():
    return ["three_kind", "four_kind", "full_house", "small_street", "large_street", "amigo_flush", "chance"]

def get_scorecard_dict():
    return {
        "ones": 0,
        "twos": 0,
        "threes": 0,
        "fours": 0,
        "fives": 0,
        "sixes": 0,
        "three_kind": 0,
        "four_kind": 0,
        "full_house": 0,
        "small_street": 0,
        "large_street": 0,
        "amigo_flush": 0,
        "chance": 0
    }
    
def get_scoreboard_names():
    return {
        "ones": "Einser",
        "twos": "Zweier",
        "threes": "Dreier",
        "fours": "Vierer",
        "fives": "Fünfer",
        "sixes": "Sechser",
        "three_kind": "Dreierpasch",
        "four_kind": "Viererpasch",
        "full_house": "Full House",
        "small_street": "Kleine Straße",
        "large_street": "Große Straße",
        "amigo_flush": "Kniffel",
        "chance": "Chance"
    }