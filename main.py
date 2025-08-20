import arcade

# --- Constants ---
WINDOW_WIDTH = 600
WINDOW_HEIGHT = 600
WINDOW_TITLE = "Turn-Based Board Game Example"

ROWS = 8
COLS = 8
CELL_SIZE = 60
MARGIN = 5

PLAYER_COLORS = [arcade.color.RED, arcade.color.BLUE]


class BoardGame(arcade.Window):
    def __init__(self):
        super().__init__(WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE)
        arcade.set_background_color(arcade.color.ALMOND)

        # Track whose turn it is (0 or 1)
        self.current_player = 0

        # Board state: None = empty, 0 = player 0, 1 = player 1
        self.board = [[None for _ in range(COLS)] for _ in range(ROWS)]

    def draw_board(self):
        # Calculate grid size
        grid_width = COLS * CELL_SIZE + (COLS - 1) * MARGIN
        grid_height = ROWS * CELL_SIZE + (ROWS - 1) * MARGIN

        # Calculate padding to center the grid
        padding_x = (WINDOW_WIDTH - grid_width) / 2
        padding_y = (WINDOW_HEIGHT - grid_height) / 2

        for row in range(ROWS):
            for col in range(COLS):
                left = padding_x + col * (CELL_SIZE + MARGIN)
                bottom = padding_y + row * (CELL_SIZE + MARGIN)
                right = left + CELL_SIZE
                top = bottom + CELL_SIZE

                # Draw cell background
                arcade.draw_lrbt_rectangle_filled(
                    left, right, bottom, top,
                    arcade.color.LIGHT_GRAY
                )

                # Draw cell border
                arcade.draw_lrbt_rectangle_outline(
                    left, right, bottom, top,
                    arcade.color.BLACK,
                    border_width=2
                )

                # Draw piece if exists
                piece = self.board[row][col]
                if piece is not None:
                    arcade.draw_circle_filled(
                        left + CELL_SIZE / 2,
                        bottom + CELL_SIZE / 2,
                        CELL_SIZE / 2 - 5,
                        PLAYER_COLORS[piece]
                    )

    def on_draw(self):
        self.clear()
        self.draw_board()

    def on_mouse_press(self, x, y, button, modifiers):
        # Calculate grid size
        grid_width = COLS * CELL_SIZE + (COLS - 1) * MARGIN
        grid_height = ROWS * CELL_SIZE + (ROWS - 1) * MARGIN
    
        # Calculate padding to center the grid
        padding_x = (WINDOW_WIDTH - grid_width) / 2
        padding_y = (WINDOW_HEIGHT - grid_height) / 2
    
        # Adjust coordinates to account for padding
        x_adj = x - padding_x
        y_adj = y - padding_y
    
        # Convert mouse click to grid coordinates
        col = int(x_adj // (CELL_SIZE + MARGIN))
        row = int(y_adj // (CELL_SIZE + MARGIN))
    
        if 0 <= row < ROWS and 0 <= col < COLS:
            # Only allow placing in empty cells
            if self.board[row][col] is None:
                self.board[row][col] = self.current_player
                # Switch turn
                self.current_player = 1 - self.current_player



def main():
    window = BoardGame()
    arcade.run()


if __name__ == "__main__":
    main()
