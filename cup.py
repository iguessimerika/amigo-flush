from dice import Dice
import random

class Cup:
    def __init__(self):
        self.hold = []
        self.throw = [Dice(500,400), Dice(300,555), Dice(444,556), Dice(576,435), Dice(265,785)]
        turn = 1
        
    def hold(dice):
        pass
    
    def release(dice):
        pass
    
    def roll(self):
        for dice in self.throw:
            dice.value = random.randint(1, 6)
    
    def get_turn(self):
        return self.turn
    
    def get_dice(self):
        return self.throw
    
    