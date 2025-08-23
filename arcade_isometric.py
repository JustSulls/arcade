"""
Isometric 4x4 Grid with Static Custom Text
"""
import arcade

# Grid settings
ROW_COUNT = 4
COLUMN_COUNT = 4

# Tile size
TILE_WIDTH = 200
TILE_HEIGHT = 100

SCREEN_WIDTH = 900
SCREEN_HEIGHT = 600


PLACE_NAMES = ['The Shire', 'Cardolan', 'Endewaith', 'Gap of Rohan',
               'Arthedain', 'Eregion', 'Moria', 'Rohan', 
               'Rhudaur', 'Misty Mountains', 'Fangorn', 'Gondor',
               'The High Pass', 'Mirkwood', 'Dagorlad', 'Mordor']

class MyGame(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, "Isometric Grid with Text")
        arcade.set_background_color(arcade.color.ASH_GREY)

        # Each tile stores {active: 0/1, text: str}
        # self.grid = [[{"active": 0, "text": f"{row},{col}"}  # <-- custom init text
        #              for col in range(COLUMN_COUNT)] for row in range(ROW_COUNT)]
        
        self.grid = []
        i = 0
        for row in range(ROW_COUNT):
            row_list = []
            for col in range(COLUMN_COUNT):
                row_list.append({"active": 0, "text": PLACE_NAMES[i]})
                i += 1
            self.grid.append(row_list)

        # Origin point for the grid
        self.origin_x = SCREEN_WIDTH // 2
        self.origin_y = 100

    def grid_to_screen(self, row, col):
        """Convert grid coordinates to screen x, y (center of diamond)."""
        x = self.origin_x + (col - row) * (TILE_WIDTH // 2)
        y = self.origin_y + (col + row) * (TILE_HEIGHT // 2)
        return x, y

    def on_draw(self):
        self.clear()

        # Draw all tiles
        for row in range(ROW_COUNT):
            for col in range(COLUMN_COUNT):
                cx, cy = self.grid_to_screen(row, col)

                tile = self.grid[row][col]
                color = arcade.color.GREEN if tile["active"] else arcade.color.WHITE

                # Diamond points
                points = [
                    (cx, cy + TILE_HEIGHT // 2),      # top
                    (cx + TILE_WIDTH // 2, cy),       # right
                    (cx, cy - TILE_HEIGHT // 2),      # bottom
                    (cx - TILE_WIDTH // 2, cy),       # left
                ]
                arcade.draw_polygon_filled(points, color)
                arcade.draw_polygon_outline(points, arcade.color.BLACK, 2)

                # Always draw the tile's label
                arcade.draw_text(
                    tile["text"],
                    cx, cy,
                    arcade.color.BLACK,
                    12,
                    anchor_x="center",
                    anchor_y="center"
                )

    def on_mouse_press(self, x, y, button, modifiers):
        """Optional: toggle tile color when clicked."""
        # Convert screen → grid
        dx = x - self.origin_x
        dy = y - self.origin_y
        col = (dx / (TILE_WIDTH / 2) + dy / (TILE_HEIGHT / 2)) / 2
        row = (dy / (TILE_HEIGHT / 2) - dx / (TILE_WIDTH / 2)) / 2

        row, col = int(round(row)), int(round(col))
        if 0 <= row < ROW_COUNT and 0 <= col < COLUMN_COUNT:
            self.grid[row][col]["active"] = 1 - self.grid[row][col]["active"]


def main():
    MyGame()
    arcade.run()


if __name__ == "__main__":
    main()
