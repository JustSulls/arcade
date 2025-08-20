import arcade

# --- Constants ---
WINDOW_WIDTH = 600
WINDOW_HEIGHT = 600
WINDOW_TITLE = "Pyramid Board Example"

CELL_SIZE = 50
MARGIN = 5
PLAYER_COLORS = [arcade.color.RED, arcade.color.BLUE]

# Pyramid layout: number of cells per row
PYRAMID_ROWS = [1, 2, 3, 4, 3, 2, 1]


class PyramidBoard(arcade.Window):
    def __init__(self):
        super().__init__(WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE)
        arcade.set_background_color(arcade.color.ALMOND)

        self.current_player = 0

        # Create the board as a list of lists; each row has variable length
        self.board = [[None for _ in range(count)] for count in PYRAMID_ROWS]

    def draw_board(self):
        total_rows = len(PYRAMID_ROWS)
        # Calculate total height of the pyramid
        grid_height = total_rows * CELL_SIZE + (total_rows - 1) * MARGIN
        padding_y = (WINDOW_HEIGHT - grid_height) / 2

        for row_index, row_count in enumerate(PYRAMID_ROWS):
            # Calculate horizontal padding to center the row
            row_width = row_count * CELL_SIZE + (row_count - 1) * MARGIN
            padding_x = (WINDOW_WIDTH - row_width) / 2

            for col_index in range(row_count):
                x = padding_x + col_index * (CELL_SIZE + MARGIN)
                y = padding_y + (total_rows - row_index - 1) * (CELL_SIZE + MARGIN)

                # Draw cell background
                arcade.draw_rectangle_filled(
                    x + CELL_SIZE / 2, y + CELL_SIZE / 2,
                    CELL_SIZE, CELL_SIZE,
                    arcade.color.LIGHT_GRAY
                )

                # Draw cell border
                arcade.draw_rectangle_outline(
                    x + CELL_SIZE / 2, y + CELL_SIZE / 2,
                    CELL_SIZE, CELL_SIZE,
                    arcade.color.BLACK, 2
                )

                # Draw piece if exists
                piece = self.board[row_index][col_index]
                if piece is not None:
                    arcade.draw_circle_filled(
                        x + CELL_SIZE / 2,
                        y + CELL_SIZE / 2,
                        CELL_SIZE / 2 - 5,
                        PLAYER_COLORS[piece]
                    )

    def on_draw(self):
        self.clear()
        self.draw_board()

    def on_mouse_press(self, x, y, button, modifiers):
        total_rows = len(PYRAMID_ROWS)
        grid_height = total_rows * CELL_SIZE + (total_rows - 1) * MARGIN
        padding_y = (WINDOW_HEIGHT - grid_height) / 2

        for row_index, row_count in enumerate(PYRAMID_ROWS):
            row_width = row_count * CELL_SIZE + (row_count - 1) * MARGIN
            padding_x = (WINDOW_WIDTH - row_width) / 2

            for col_index in range(row_count):
                cell_x1 = padding_x
                cell_x2 = padding_x + CELL_SIZE
                cell_y1 = padding_y + (total_rows - row_index - 1) * (CELL_SIZE + MARGIN)
                cell_y2 = cell_y1 + CELL_SIZE

                if cell_x1 <= x <= cell_x2 and cell_y1 <= y <= cell_y2:
                    if self.board[row_index][col_index] is None:
                        self.board[row_index][col_index] = self.current_player
                        self.current_player = 1 - self.current_player
                        return


def main():
    window = PyramidBoard()
    arcade.run()


if __name__ == "__main__":
    main()
