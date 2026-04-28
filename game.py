import pygame, menu, player, scorecard

class Game:
    def __init__(self):
        self.count_turns = 0

        self.width = 900
        self.height = 600
        self.window = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Kniffel")

        self.clock = pygame.time.Clock()

        self.title_font = pygame.font.SysFont(None, 70)
        self.font = pygame.font.SysFont(None, 40)

        self.menu = menu.Menu(self.window)

        # list of players (objects)
        self.players = []

        # current game state
        self.state = "menu"

        # name input
        self.current_input = ""
        self.current_player_index = 0

        self.running = True
        
    def draw(self):
        """Draws the menu or game based on the state of the game"""
        if self.state == "menu":
            self.menu.draw()

        elif self.state == "game":
            self.draw_game()
            
    def draw_text(self, text, x, y, font=None, color=(255, 255, 255)):
        """Displays text"""
        if font is None:
            font = self.font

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

            elif event.key == pygame.K_BACKSPACE:
                self.current_input = self.current_input[:-1]

            else:
                # max name length
                if len(self.current_input) < 15:
                    self.current_input += event.unicode

    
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
        self.window.fill((20, 90, 40))

        self.draw_text("Kniffel-Spielfeld", 280, 50, self.title_font)

        y = 150

        for player in self.players:
            self.draw_text(player.name, 100, y)
            self.draw_text("Punkte: 0", 350, y)
            y += 50

    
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

            pygame.display.flip()
            self.clock.tick(60)

        pygame.quit()
    
# check if the player wants to quit the game, returns the running variable
def quit(event):
    running = True
    if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            running = False

    return running