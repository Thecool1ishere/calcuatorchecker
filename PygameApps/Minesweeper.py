import pygame
import random
import sys
import json
from datetime import datetime
import os

pygame.init()
pygame.mixer.init()
songs = os.listdir("./songs")
pygame.mixer.music.load(os.path.join("./songs", songs[1]))
pygame.mixer.music.play(-1)
# --- DIFFICULTY CONFIGURATION ---
DIFFICULTIES = {
    # Reverted to 50px tile size
    "Easy": {"rows": 10, "cols": 10, "mines": 10, "tile_size": 50}, 
    # Reverted to 40px tile size
    "Medium": {"rows": 16, "cols": 16, "mines": 40, "tile_size": 40}, 
    # Reverted to 30px tile size
    "Hard": {"rows": 20, "cols": 20, "mines": 90, "tile_size": 30},
    # Reverted to 25px tile size
    "Extreme": {"rows": 25, "cols": 25, "mines": 125, "tile_size": 25},
}

# Initial default values (will be overridden upon game start)
TILE_SIZE = 40
BOARD_ROWS = 16
BOARD_COLS = 16
MINE_COUNT = 40
CAPTION = "Pygame Minesweeper"
SCORE_FILE = "highscores.json"
MAX_SCORES = 10

# --- COLOR DEFINITIONS ---
WHITE = (255, 255, 255)
GRAY_LIGHT = (200, 200, 200)
GRAY_MED = (160, 160, 160)
GRAY_DARK = (120, 120, 120)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 150, 0) # Primary Green
GREEN_BUTTON = (50, 200, 50) # Brighter Green for Buttons
GREEN_SELECTED = (70, 220, 70) # Slightly brighter green for selected button (used instead of white border)
BLUE = (0, 0, 255)
ORANGE = (255, 165, 0)
YELLOW = (255, 255, 0)
GOLD = (255, 215, 0)

NUMBER_COLORS = {
    1: BLUE,
    2: GREEN,
    3: RED,
    4: (0, 0, 128),
    5: (128, 0, 0),
    6: (0, 128, 128),
    7: BLACK,
    8: GRAY_DARK
}

# Global fonts (defined dynamically later, except for fixed UI fonts)
# FONT (for tile numbers) will be set in start_new_game based on TILE_SIZE
FONT = None 
STATUS_FONT = pygame.font.SysFont("sans-serif", 20, bold=True)
SCORE_TITLE_FONT = pygame.font.SysFont("sans-serif", 32, bold=True)
SCORE_ITEM_FONT = pygame.font.SysFont("sans-serif", 24)
# --- ADDED: A smaller font for narrow screens ---
SCORE_ITEM_FONT_SMALL = pygame.font.SysFont("sans-serif", 18, bold=True)
STATUS_FONT_SMALL = pygame.font.SysFont("sans-serif", 16, bold=True)


# Global variables to store screen and board dimensions
SCREEN = None
SCREEN_WIDTH = 0
SCREEN_HEIGHT = 0

def save_scores(scores):
    try:
        def sort_key(s):
            status = s.get('status', 'Win') 
            
            # Wins sorted by time (lowest first) -> (0, time)
            if status == 'Win':
                return (0, s.get('time', 999))
            # Losses sorted by revealed_tiles (highest first) -> (1, -revealed_tiles)
            else:
                return (1, -s.get('revealed_tiles', 0))

        scores.sort(key=sort_key)
        scores = scores[:MAX_SCORES]
        with open(SCORE_FILE, 'w') as f:
            json.dump(scores, f, indent=4)
    except IOError as e:
        print(f"Error saving scores: {e}")

def load_scores():
    if not os.path.exists(SCORE_FILE):
        return []
    try:
        with open(SCORE_FILE, 'r') as f:
            scores = json.load(f)
            if isinstance(scores, list):
                return scores
            return []
    except (json.JSONDecodeError, IOError):
        return []

def reset_scores():
    """Deletes the highscores file to reset the leaderboard."""
    try:
        if os.path.exists(SCORE_FILE):
            os.remove(SCORE_FILE)
            print("Scoreboard reset successfully.")
            return True
        return False
    except IOError as e:
        print(f"Error resetting scores: {e}")
        return False


class Tile:
    def __init__(self, is_mine=False):
        self.is_mine = is_mine
        self.is_revealed = False
        self.is_flagged = False
        self.neighbor_mines = 0

class MinesweeperBoard:
    def __init__(self, rows, cols, mines):
        self.rows = rows
        self.cols = cols
        self.mines = mines
        self.board = []
        self.game_over = False
        self.win = False
        self.flags_placed = 0
        self.revealed_tiles = 0
        self.mines_found = 0 # Track correctly flagged mines

        self.game_started = False
        self.start_time = 0
        self.elapsed_time = 0

        self.new_high_score = False
        self.player_name = "___"

        self._initialize_board()
        self._place_mines()
        self._calculate_neighbors()

    def get_status_string(self):
        return "Win" if self.win else "Loss"

    def calculate_mines_found(self):
        correctly_flagged = 0
        for r in range(self.rows):
            for c in range(self.cols):
                tile = self.board[r][c]
                if tile.is_flagged and tile.is_mine:
                    correctly_flagged += 1
        return correctly_flagged

    def _initialize_board(self):
        self.board = [[Tile() for _ in range(self.cols)] for _ in range(self.rows)]

    def _place_mines(self):
        mine_locations = set()
        while len(mine_locations) < self.mines:
            r = random.randint(0, self.rows - 1)
            c = random.randint(0, self.cols - 1)
            mine_locations.add((r, c))

        for r, c in mine_locations:
            self.board[r][c].is_mine = True

    def _get_neighbors(self, r, c):
        neighbors = []
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                nr, nc = r + dr, c + dc
                if 0 <= nr < self.rows and 0 <= nc < self.cols:
                    neighbors.append((nr, nc))
        return neighbors

    def _calculate_neighbors(self):
        for r in range(self.rows):
            for c in range(self.cols):
                tile = self.board[r][c]
                if not tile.is_mine:
                    mine_count = 0
                    for nr, nc in self._get_neighbors(r, c):
                        if self.board[nr][nc].is_mine:
                            mine_count += 1
                    tile.neighbor_mines = mine_count

    def reveal_tile(self, r, c):
        if self.game_over:
            return

        tile = self.board[r][c]
        if tile.is_revealed or tile.is_flagged:
            return
            
        if not self.game_started:
            self.game_started = True
            self.start_time = pygame.time.get_ticks()
        
        tile.is_revealed = True
        self.revealed_tiles += 1


        if tile.is_mine:
            self.game_over = True
            self.win = False
            self._check_for_high_score()
            return

        if tile.neighbor_mines == 0:
            for nr, nc in self._get_neighbors(r, c):
                if not self.board[nr][nc].is_revealed and not self.board[nr][nc].is_flagged:
                    self.reveal_tile(nr, nc)
                    
        if self.revealed_tiles == (self.rows * self.cols) - self.mines:
            self.game_over = True
            self.win = True
            self._check_for_high_score()

    def _check_for_high_score(self):
        # self.mines_found = self.calculate_mines_found() # Removed
        scores = load_scores()
        
        current_score_data = {
            "status": self.get_status_string(),
            "time": self.elapsed_time,
            "revealed_tiles": self.revealed_tiles,
            # "mines_found": self.mines_found, # Removed
            "name": self.player_name, 
        }

        def sort_key(s):
            status = s.get('status', 'Win') 
            if status == 'Win':
                return (0, s.get('time', 999))
            else:
                return (1, -s.get('revealed_tiles', 0))

        scores_temp = scores + [current_score_data]
        scores_temp.sort(key=sort_key)
        
        # Check if the current score made it into the top MAX_SCORES
        if current_score_data in scores_temp[:MAX_SCORES]:
            self.new_high_score = True
            
        if self.player_name == "___":
            self.player_name = ""
        
    def submit_score(self):
        if not self.new_high_score:
            return

        scores = load_scores()
        
        new_score = {
            "time": self.elapsed_time,
            "name": self.player_name,
            "status": self.get_status_string(),
            "revealed_tiles": self.revealed_tiles,
            # "mines_found": self.calculate_mines_found() # Removed
        }
        
        scores.append(new_score)
        save_scores(scores)
        self.new_high_score = False

    def toggle_flag(self, r, c):
        if self.game_over:
            return

        tile = self.board[r][c]
        if tile.is_revealed:
            return

        tile.is_flagged = not tile.is_flagged
        self.flags_placed += 1 if tile.is_flagged else -1
        self.flags_placed = max(0, self.flags_placed)

    def chord_tile(self, r, c):
        if self.game_over:
            return

        tile = self.board[r][c]
        if not tile.is_revealed:
            return

        neighbors = self._get_neighbors(r, c)
        flag_count = 0
        for nr, nc in neighbors:
            if self.board[nr][nc].is_flagged:
                flag_count += 1

        if flag_count == tile.neighbor_mines:
            for nr, nc in neighbors:
                neighbor_tile = self.board[nr][nc]
                if not neighbor_tile.is_revealed and not neighbor_tile.is_flagged:
                    self.reveal_tile(nr, nc)

def draw_tile(screen, tile, r, c, game_over, is_win, tile_size, font):
    """Draws a single tile, adapted to take tile_size and font."""
    x = c * tile_size
    y = r * tile_size
    rect = pygame.Rect(x, y, tile_size, tile_size)

    if tile.is_revealed:
        pygame.draw.rect(screen, GRAY_LIGHT, rect)
        pygame.draw.rect(screen, GRAY_DARK, rect, 1)

        if tile.is_mine:
            pygame.draw.circle(screen, RED, rect.center, int(tile_size * 0.4))
            pygame.draw.circle(screen, BLACK, rect.center, int(tile_size * 0.3))
        elif tile.neighbor_mines > 0:
            text = font.render(str(tile.neighbor_mines), True, NUMBER_COLORS.get(tile.neighbor_mines, BLACK))
            text_rect = text.get_rect(center=rect.center)
            screen.blit(text, text_rect)
    else:
        pygame.draw.rect(screen, GRAY_DARK, rect, 0)
        pygame.draw.line(screen, WHITE, (x, y), (x + tile_size - 1, y))
        pygame.draw.line(screen, WHITE, (x, y), (x, y + tile_size - 1))

        if game_over and not is_win:
            
            if tile.is_mine and not tile.is_flagged:
                pygame.draw.rect(screen, GRAY_MED, rect, 0)
                pygame.draw.circle(screen, BLACK, rect.center, int(tile_size * 0.3))

            elif tile.is_flagged and not tile.is_mine:
                pygame.draw.rect(screen, GRAY_LIGHT, rect)
                pygame.draw.rect(screen, GRAY_DARK, rect, 1)
                
                # Flagpole
                pygame.draw.line(screen, BLACK, (x + tile_size // 2, y + tile_size // 4), (x + tile_size // 2, y + tile_size * 3 // 4), 2)
                # Flag
                flag_points = [
                    (x + tile_size // 2, y + tile_size // 4),
                    (x + tile_size // 4, y + tile_size // 4), 
                    (x + tile_size // 2, y + tile_size // 2)
                ]
                pygame.draw.polygon(screen, ORANGE, flag_points)
                # Error X
                # Scaling the X size based on tile_size
                line_padding = max(3, tile_size // 10) 
                line_thickness = max(2, tile_size // 15)
                
                pygame.draw.line(screen, RED, (x + line_padding, y + line_padding), (x + tile_size - line_padding, y + tile_size - line_padding), line_thickness)
                pygame.draw.line(screen, RED, (x + tile_size - line_padding, y + line_padding), (x + line_padding, y + tile_size - line_padding), line_thickness)
                
            elif tile.is_flagged and tile.is_mine:
                 # Flagpole
                 pygame.draw.line(screen, BLACK, (x + tile_size // 2, y + tile_size // 4), (x + tile_size // 2, y + tile_size * 3 // 4), 2)
                 # Correct Flag
                 flag_points = [
                    (x + tile_size // 2, y + tile_size // 4),
                    (x + tile_size // 4, y + tile_size // 4), 
                    (x + tile_size // 2, y + tile_size // 2)
                 ]
                 pygame.draw.polygon(screen, GREEN, flag_points)
                 
        elif tile.is_flagged:
            # Flagpole
            pygame.draw.line(screen, BLACK, (x + tile_size // 2, y + tile_size // 4), (x + tile_size // 2, y + tile_size * 3 // 4), 2)
            # Flag
            flag_points = [
                (x + tile_size // 2, y + tile_size // 4),
                (x + tile_size // 4, y + tile_size // 4), 
                (x + tile_size // 2, y + tile_size // 2)
            ]
            pygame.draw.polygon(screen, ORANGE, flag_points)


def draw_status(screen, board, screen_width, screen_height):
    """Draws the status bar, adapted to take dynamic screen dimensions."""
    status_bar_rect = pygame.Rect(0, screen_height - 50, screen_width, 50)
    pygame.draw.rect(screen, BLACK, status_bar_rect)
    
    mines_text = STATUS_FONT.render(f"Mines: {board.mines - board.flags_placed}", True, WHITE)
    screen.blit(mines_text, (10, screen_height - 40))

    time_text = STATUS_FONT.render(f"Time: {board.elapsed_time:03d}s", True, WHITE)
    screen.blit(time_text, (screen_width - time_text.get_width() - 10, screen_height - 40))
    
    reset_rect = None # Initialize reset button rect

    if board.game_over:
        if board.win:
            message = "YOU WIN! (Click to see scores)"
            color = GREEN
        else:
            message = f"GAME OVER! Tiles Destroyed: {board.revealed_tiles} (Click to see scores)"
            color = RED
        
        # --- DYNAMIC FONT SIZING FOR GAME OVER MESSAGE ---
        game_text_surface = STATUS_FONT.render(message, True, color)
        game_text_font = STATUS_FONT
        
        # Check if text is too wide for the space between timer and mine count
        available_width = screen_width - time_text.get_width() - mines_text.get_width() - 30 # 30px padding
        if game_text_surface.get_width() > available_width:
            # If too wide, create a smaller font
            # Calculate new size based on ratio
            try:
                scale_factor = available_width / game_text_surface.get_width()
                new_font_size = int(STATUS_FONT.get_height() * scale_factor)
                new_font_size = max(8, new_font_size) # Don't let it get too small
                
                game_text_font = pygame.font.SysFont("sans-serif", new_font_size, bold=True)
                game_text_surface = game_text_font.render(message, True, color)
            except Exception:
                # Fallback in case of calculation error
                game_text_surface = game_text_font.render("GAME OVER", True, color)

        text_rect = game_text_surface.get_rect(center=(screen_width // 2, screen_height - 25))
        screen.blit(game_text_surface, text_rect)
    
    # Show Reset Scores button only when the game is not active (not started)
    elif not board.game_started:
        # --- Reset Scores Button (now green) ---
        button_w = 150
        button_h = 40
        button_x = (screen_width // 2) - (button_w // 2)
        button_y = screen_height - 45 # Centered vertically in the 50px high status bar
        
        # Only draw if it fits
        if button_x > mines_text.get_width() + 10:
            reset_rect = pygame.Rect(button_x, button_y, button_w, button_h)
            
            # Draw Button in Green
            pygame.draw.rect(screen, GREEN_BUTTON, reset_rect, 0, 5) # Fill
            pygame.draw.rect(screen, WHITE, reset_rect, 2, 5) # Border
            
            # Draw Button Text
            reset_text = STATUS_FONT.render("Reset Scores", True, WHITE)
            text_rect = reset_text.get_rect(center=reset_rect.center)
            screen.blit(reset_text, text_rect)

    return reset_rect

def draw_scoreboard_overlay(screen, board, all_scores, screen_width, screen_height):
    """Draws the scoreboard, with column widths scaled to the screen size."""
    overlay = pygame.Surface((screen_width, screen_height))
    overlay.set_alpha(200)
    overlay.fill(BLACK)
    screen.blit(overlay, (0, 0))

    scores = all_scores[:MAX_SCORES]

    title_text = SCORE_TITLE_FONT.render("Top Scores: Speed & Progress", True, GOLD)
    title_rect = title_text.get_rect(center=(screen_width // 2, 40))
    screen.blit(title_text, title_rect)

    start_y = 120 
    line_height = 40 
    
    # --- DYNAMIC FONT AND HEADERS ---
    # REVERTED: Use the same font and headers for all screen sizes per user request.
    current_font = SCORE_ITEM_FONT
    header_data = ["#", "Status", "Time / Tiles Destroyed", "Name"] # Removed "Mines Found"
    loss_text = "tiles destroyed"
    
    # --- DYNAMIC COLUMN WIDTHS ---
    # Use 95% of the screen width for the table
    total_width = screen_width * 0.95
    # Define widths as percentages of the total width
    # Adjusted percentages: Removed Mines Found column, redistributed space
    col_widths = [
        int(total_width * 0.10), # Rank
        int(total_width * 0.20), # Status (Increased)
        int(total_width * 0.50), # Time / Tiles (Increased)
        int(total_width * 0.20)  # Name (Increased)
    ]
    start_x = (screen_width - total_width) // 2
    
    # Draw Header
    current_x = start_x
    for i, header in enumerate(header_data):
        header_text = current_font.render(header, True, GRAY_LIGHT)
        screen.blit(header_text, (current_x, start_y))
        current_x += col_widths[i]

    # Draw Scores
    for i, score in enumerate(scores):
        status = score.get('status', 'Win')
        # mines_found = score.get('mines_found', 0) # Removed

        # Primary Metric calculation and display
        if status == 'Win':
            metric_display = f"{score.get('time', 999):3d}s (Time)"
            color = GREEN
        else:
            # Modified to include time for losses as well
            tiles = score.get('revealed_tiles', 0)
            time = score.get('time', 0)
            metric_display = f"{tiles:3d} {loss_text} ({time:3d}s)" # Use dynamic loss text
            color = RED
            
        # Highlight current score or top score
        is_current_entry = (board and score.get('name') == board.player_name and
                            score.get('status') == board.get_status_string())

        score_color = GOLD if i == 0 else WHITE
        if is_current_entry:
            score_color = YELLOW

        row_data = [
            f"{i + 1:2}.", 
            status, 
            metric_display, 
            # f"{mines_found:3d}", # Removed
            score.get('name', 'N/A')
        ]
        
        current_x = start_x
        row_y = start_y + (i + 1) * line_height
        for j, data in enumerate(row_data):
            
            text_surface = current_font.render(data, True, score_color)
            
            # Clip text if it's too wide for the column
            if text_surface.get_width() > col_widths[j]:
                clip_rect = pygame.Rect(current_x, row_y, col_widths[j] - 5, text_surface.get_height())
                screen.blit(text_surface, (current_x, row_y), clip_rect)
            else:
                # This was missing and caused the IndentationError
                screen.blit(text_surface, (current_x, row_y))

            current_x += col_widths[j]
        
    
    # --- DYNAMIC FONT FOR BOTTOM PROMPT ---
    current_prompt_font = STATUS_FONT
    # Use smaller font only if screen is very narrow
    if screen_width < 550: # Adjusted threshold to primarily target Easy mode (500px)
        current_prompt_font = STATUS_FONT_SMALL

    if not board or not board.new_high_score:
        # Restart text below if no high score is pending submission
        restart_text = current_prompt_font.render("Click anywhere else to start a new game.", True, WHITE)
        # Positioned to look correct on the larger screen
        restart_rect = restart_text.get_rect(center=(screen_width // 2, screen_height - 80)) 
        screen.blit(restart_text, restart_rect)
        
    else:
        # High Score Entry Prompt (if active)
        status_string = board.get_status_string().upper()
        if board.win:
            metric_value = f"{board.elapsed_time}s"
        else:
            metric_value = f"{board.revealed_tiles} tiles destroyed"
            
        prompt = f"New High Score ({status_string}): {metric_value}! Enter Name (Max 3 chars): {board.player_name}" # Removed "Mines Found"
        
        # --- DYNAMIC FONT SIZING FOR HIGH SCORE PROMPT ---
        prompt_surface = current_prompt_font.render(prompt, True, GREEN)
        
        if prompt_surface.get_width() > screen_width - 20: # -20 for padding
            # If too wide, try to find a font size that fits
            try:
                scale_factor = (screen_width - 20) / prompt_surface.get_width()
                new_font_size = int(current_prompt_font.get_height() * scale_factor)
                new_font_size = max(8, new_font_size) # Don't let it get too small

                current_prompt_font = pygame.font.SysFont("sans-serif", new_font_size, bold=True)
                prompt_surface = current_prompt_font.render(prompt, True, GREEN)
            except Exception:
                # Fallback in case of calculation error
                prompt_surface = current_prompt_font.render("New High Score! Enter Name...", True, GREEN)

        prompt_rect = prompt_surface.get_rect(center=(screen_width // 2, screen_height - 80)) 
        screen.blit(prompt_surface, prompt_rect)
        
    return None 

def draw_menu(screen, screen_width, screen_height, selected_difficulty):
    """Draws the difficulty selection menu, adapted for the larger screen."""
    screen.fill(BLACK)
    
    title_text = SCORE_TITLE_FONT.render("Select Difficulty", True, GOLD)
    # Title centered at the top
    title_rect = title_text.get_rect(center=(screen_width // 2, 100)) 
    screen.blit(title_text, title_rect)
    
    # Increased offset to center buttons better on the taller 900px screen
    y_offset = 150 # Reverted to 150
    button_height = 60 
    button_width = 400
    spacing = 15 
    
    button_rects = {}
    
    for i, (level, config) in enumerate(DIFFICULTIES.items()):
        rect = pygame.Rect(
            (screen_width - button_width) // 2, 
            y_offset + i * (button_height + spacing), 
            button_width, 
            button_height
        )
        button_rects[level] = rect
        
        # Use a slightly brighter green for the selected button instead of a white border
        color = GREEN_SELECTED if level == selected_difficulty else GREEN_BUTTON
        
        # Draw button fill
        pygame.draw.rect(screen, color, rect, 0, 10)
        
        # Draw text
        info = f"{level}: {config['rows']}x{config['cols']} ({config['mines']} mines)"
        # Use a slightly smaller font for the smaller buttons
        menu_font = pygame.font.SysFont("sans-serif", 28, bold=True) 
        text_surface = menu_font.render(info, True, WHITE)
        text_rect = text_surface.get_rect(center=rect.center)
        screen.blit(text_surface, text_rect)
        
    return button_rects

def start_new_game(difficulty_name):
    """Initializes the board and screen based on selected difficulty."""
    global TILE_SIZE, BOARD_ROWS, BOARD_COLS, MINE_COUNT, SCREEN, SCREEN_WIDTH, SCREEN_HEIGHT, FONT
    
    config = DIFFICULTIES[difficulty_name]
    
    BOARD_ROWS = config["rows"]
    BOARD_COLS = config["cols"]
    MINE_COUNT = config["mines"]
    TILE_SIZE = config["tile_size"]
    
    SCREEN_WIDTH = BOARD_COLS * TILE_SIZE
    SCREEN_HEIGHT = BOARD_ROWS * TILE_SIZE + 50 # +50 for status bar
    
    # Reinitialize screen with new size
    SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    # Reinitialize the dynamic font size based on the new TILE_SIZE
    # Font size is now scaled relative to the tile size for better fitting/readability
    FONT_SIZE = max(10, int(TILE_SIZE * 0.70)) 
    FONT = pygame.font.SysFont("monospace", FONT_SIZE, bold=True)
    
    return MinesweeperBoard(BOARD_ROWS, BOARD_COLS, MINE_COUNT)

def main():
    global SCREEN, SCREEN_WIDTH, SCREEN_HEIGHT, FONT
    
    # Reverting FIXED size for the menu/scoreboard screen back to 900x550
    SCREEN_WIDTH_DEFAULT = 900 
    SCREEN_HEIGHT_DEFAULT = 550
    
    SCREEN = pygame.display.set_mode((SCREEN_WIDTH_DEFAULT, SCREEN_HEIGHT_DEFAULT))
    SCREEN_WIDTH = SCREEN_WIDTH_DEFAULT
    SCREEN_HEIGHT = SCREEN_HEIGHT_DEFAULT

    pygame.display.set_caption(CAPTION)
    clock = pygame.time.Clock()
    
    current_state = 'MENU'
    board = None
    show_scoreboard = False
    all_scores = load_scores()
    
    selected_difficulty = "Medium" # Default selection

    running = True
    reset_button_rect = None 

    while running:
        
        if current_state == 'GAME' and board and board.game_started and not board.game_over:
            board.elapsed_time = (pygame.time.get_ticks() - board.start_time) // 1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = event.pos
                
                if current_state == 'MENU':
                    # Redraw menu to ensure correct button rects are available
                    button_rects = draw_menu(SCREEN, SCREEN_WIDTH_DEFAULT, SCREEN_HEIGHT_DEFAULT, selected_difficulty)
                    for level, rect in button_rects.items():
                        if rect.collidepoint(mouse_pos):
                            selected_difficulty = level
                            board = start_new_game(selected_difficulty)
                            current_state = 'GAME'
                            # SCREEN_WIDTH/HEIGHT are updated in start_new_game
                            break
                    
                elif current_state == 'GAME':
                    
                    # Check for Reset Button click on the status bar (only visible when game is not started)
                    if reset_button_rect and reset_button_rect.collidepoint(mouse_pos):
                        if reset_scores():
                            # Go back to menu after reset
                            current_state = 'MENU' 
                            # Reset screen size to menu default
                            SCREEN = pygame.display.set_mode((SCREEN_WIDTH_DEFAULT, SCREEN_HEIGHT_DEFAULT))
                            SCREEN_WIDTH = SCREEN_WIDTH_DEFAULT
                            SCREEN_HEIGHT = SCREEN_HEIGHT_DEFAULT
                            all_scores = load_scores()
                            show_scoreboard = False
                        break 
                    
                    if show_scoreboard:
                        # Scoreboard logic (Restart Game / Go to Menu) - restricted if new high score is pending submission
                        if not board.new_high_score:
                            # Start new game (goes back to menu)
                            board = None 
                            current_state = 'MENU'
                            # Reset screen size to menu default
                            SCREEN = pygame.display.set_mode((SCREEN_WIDTH_DEFAULT, SCREEN_HEIGHT_DEFAULT))
                            SCREEN_WIDTH = SCREEN_WIDTH_DEFAULT
                            SCREEN_HEIGHT = SCREEN_HEIGHT_DEFAULT
                            all_scores = load_scores()
                            show_scoreboard = False
                            break
                    
                    # Game Logic Click
                    elif not board.game_over and not show_scoreboard:
                        mouse_x, mouse_y = event.pos
                        # Ensure click is within the actual board area
                        if 0 <= mouse_x < BOARD_COLS * TILE_SIZE and 0 <= mouse_y < BOARD_ROWS * TILE_SIZE:
                            c = mouse_x // TILE_SIZE
                            r = mouse_y // TILE_SIZE
                            tile = board.board[r][c] 

                            if event.button == 1:
                                board.reveal_tile(r, c)
                                
                            elif event.button == 3:
                                if tile.is_revealed:
                                    board.chord_tile(r, c)
                                else:
                                    board.toggle_flag(r, c)
                    
                    # Game Over Click (Show Scoreboard)
                    elif board.game_over and not show_scoreboard:
                        show_scoreboard = True
                        
            if current_state == 'GAME' and board and board.new_high_score and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    if board.player_name != "":
                        board.submit_score()
                        all_scores = load_scores()
                    
                    # Go back to menu after submission
                    board = None 
                    current_state = 'MENU'
                    # Reset screen size to menu default
                    SCREEN = pygame.display.set_mode((SCREEN_WIDTH_DEFAULT, SCREEN_HEIGHT_DEFAULT))
                    SCREEN_WIDTH = SCREEN_WIDTH_DEFAULT
                    SCREEN_HEIGHT = SCREEN_HEIGHT_DEFAULT
                    show_scoreboard = False
                elif event.key == pygame.K_BACKSPACE:
                    if len(board.player_name) > 0:
                        board.player_name = board.player_name[:-1]
                elif len(board.player_name) < 3 and event.unicode.isalnum():
                    board.player_name += event.unicode.upper()

        if current_state == 'MENU':
            # Draw the menu
            draw_menu(SCREEN, SCREEN_WIDTH_DEFAULT, SCREEN_HEIGHT_DEFAULT, selected_difficulty)
            
        elif current_state == 'GAME' and board:
            SCREEN.fill(WHITE)

            for r in range(board.rows):
                for c in range(board.cols):
                    # Pass the dynamic TILE_SIZE and FONT
                    # FONT is guaranteed to be set here since start_new_game was called
                    draw_tile(SCREEN, board.board[r][c], r, c, board.game_over, board.win, TILE_SIZE, FONT)

            # Draw the status bar and capture the reset button's rect if it was drawn
            reset_button_rect = draw_status(SCREEN, board, SCREEN_WIDTH, SCREEN_HEIGHT) 

            if show_scoreboard:
                all_scores = load_scores()
                # Pass the dynamic SCREEN_WIDTH and SCREEN_HEIGHT
                draw_scoreboard_overlay(SCREEN, board, all_scores, SCREEN_WIDTH, SCREEN_HEIGHT)
            
            # This handles the immediate transition to the scoreboard when game ends
            if board.game_over and not show_scoreboard and not board.new_high_score:
                show_scoreboard = True
                
        pygame.display.flip()
        
        clock.tick(30)

if __name__ == "__main__":
    main()