import pygame, menu, player, scorecard, random, cup

class Game:
    def __init__(self):
        self.count_turns = 0

        self.width = 1242
        self.height = 712
        self.window = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Kniffel")

        self.clock = pygame.time.Clock()

        self.title_font = pygame.font.SysFont(None, 70)
        self.font = pygame.font.SysFont(None, 30)

        self.menu = menu.Menu(self.window)

        # list of players (objects)
        self.players = []

        # current game state
        self.state = "menu"
        self.start = 0

        # name input
        self.current_input = ""
        self.current_player_index = 0
        
        # game board
        self.background = pygame.transform.scale(pygame.image.load("board.jpg"), (1242, 712))
        self.cup = cup.Cup()

        self.running = True
        
        self.dice_images = {i: pygame.image.load(f"dice/dice_{i}.png").convert_alpha() for i in range(1, 7)}
        for i in self.dice_images:
            self.dice_images[i] = pygame.transform.scale(self.dice_images[i], (60, 60))
        
    def draw(self):
        """Draws the menu or game based on the state of the game"""
        if self.state == "menu":
            self.menu.draw()

        elif self.state == "game":
            self.draw_game()
            
    def draw_text(self, text, x, y, font=None, color=(0, 0, 0)):
        """Displays text"""
        if font is None:
            font = self.font
            
        if self.state != "game" and color == (0, 0, 0):
            color = (255, 255, 255)

        text_surface = font.render(text, True, color)
        self.window.blit(text_surface, (x, y))
    
    
    def handle_events(self):
        """Handles all events"""
        for event in pygame.event.get():

            self.running = quit(event)

            if self.state == "menu":
                self.handle_menu_events(event)

            elif self.state == "name_input":
                self.handle_name_input_events(event)

    
    def handle_menu_events(self, event):
        """Events for the menu"""
        self.menu.handle_event(event)

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                self.state = "name_input"

    
    def handle_name_input_events(self, event):
        """Events for the name input"""
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_RETURN:

                # only save if the name isn't empty
                if self.current_input.strip() != "":
                    name = self.current_input.strip()

                    # create player object and save it
                    self.players.append(player.Player(name, scorecard.Scorecard()))

                    self.current_input = ""
                    self.current_player_index += 1

                    # if all names where put in, start the game
                    if self.current_player_index >= self.menu.player_amount:
                        self.state = "game"
                        self.set_starting_player()

            elif event.key == pygame.K_BACKSPACE:
                self.current_input = self.current_input[:-1]

            else:
                # max name length
                if len(self.current_input) < 15:
                    self.current_input += event.unicode
    
    
    def set_starting_player(self):
        """Picks a random player for the starting position."""
        
        self.current_player_index = random.randint(0, len(self.players)-1)

    
    def draw_name_input(self):
        """Draws the display for the players name input."""
        self.window.fill((30, 30, 30))

        self.draw_text("Spielernamen eingeben", 230, 80, self.title_font)

        self.draw_text(
            f"Name für Spieler {self.current_player_index + 1}:",
            100,
            220
        )

        # input field
        pygame.draw.rect(self.window, (255, 255, 255), (100, 270, 500, 50), 2)

        # input text
        self.draw_text(
            self.current_input,
            115,
            280,
            self.font,
            (220, 220, 0)
        )

        self.draw_text("Enter: Namen speichern", 100, 370)
        self.draw_text("Backspace: löschen", 100, 420)

    
    def draw_game(self):
        """Draws the game field."""
        
        self.window.blit(self.background, (0, 0))

        self.draw_text("Kniffel", 200, 20, self.title_font)
        
        curr_player = self.players[self.current_player_index]

        self.draw_text(f"Aktueller Spieler: {curr_player.get_name()}", 110, 80)
        
        # draw the scoreboard
        cat_names = scorecard.get_scoreboard_names()
        top_cats = scorecard.get_top_categories()
        bottom_cats = scorecard.get_bottom_categories()
        y = 111
        
        for cat in top_cats:
            self.draw_text(cat_names[cat], top_cats[cat], y)
            y += 38
            
        y += 80
        
        for cat in bottom_cats:
            self.draw_text(cat_names[cat], bottom_cats[cat], y)
            y += 38
            
        dice = self.cup.get_dice()
        for die in dice:
            die.draw(self.window, self.dice_images)

    
    def draw(self):
        """Draws the correct display."""
        if self.state == "menu":
            self.menu.draw()

        elif self.state == "name_input":
            self.draw_name_input()

        elif self.state == "game":
            self.draw_game()


    def run(self):
        """Runs the game."""
        while self.running:
            self.handle_events()
            self.draw()
            
            x, y = pygame.mouse.get_pos()

            self.draw_text(f"x: {x}, y: {y}", 10, 10)

            pygame.display.flip()
            self.clock.tick(60)

        pygame.quit()
    
# check if the player wants to quit the game, returns the running variable
def quit(event):
    running = True
    if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            running = False

    return running