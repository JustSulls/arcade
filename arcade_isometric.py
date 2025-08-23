"""
Isometric 4x4 Grid with Static Custom Text + Sprites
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

# Place names for tiles (row-major order)
PLACE_NAMES = [
    'The Shire', 'Cardolan', 'Endewaith', 'Gap of Rohan',
    'Arthedain', 'Eregion', 'Moria', 'Rohan', 
    'Rhudaur', 'Misty Mountains', 'Fangorn', 'Gondor',
    'The High Pass', 'Mirkwood', 'Dagorlad', 'Mordor'
]


class MyGame(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, "Isometric Grid with Text + Sprites")
        arcade.set_background_color(arcade.color.ASH_GREY)

        # Build the grid
        self.grid = []
        name_index = 0
        for row in range(ROW_COUNT):
            row_list = []
            for col in range(COLUMN_COUNT):
                row_list.append({
                    "active": 0,
                    "text": PLACE_NAMES[name_index],
                    "sprites": []  # can hold up to 4 sprites
                })
                name_index += 1
            self.grid.append(row_list)

        # Origin point for the grid
        self.origin_x = SCREEN_WIDTH // 2
        self.origin_y = 100

    def grid_to_screen(self, row, col):
        """Convert grid coordinates to screen x, y (center of diamond)."""
        x = self.origin_x + (col - row) * (TILE_WIDTH // 2)
        y = self.origin_y + (col + row) * (TILE_HEIGHT // 2)
        return x, y

    def add_sprites_by_name(self, name_list):
        """
        Add a red gem sprite to each tile whose text matches a name in name_list.
        Allows up to 4 sprites per tile.
        """
        for name in name_list:
            # Loop through all tiles
            for row in range(ROW_COUNT):
                for col in range(COLUMN_COUNT):
                    tile = self.grid[row][col]
                    if tile["text"] == name:
                        if len(tile["sprites"]) < 4:  # max 4 sprites per tile
                            sprite = arcade.Sprite(":resources:images/items/gemRed.png", scale=0.5)
                            tile["sprites"].append(sprite)
                        break  # stop checking tiles after first match for this name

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

                # Draw the tile's label centered
                arcade.draw_text(
                    tile["text"],
                    cx, cy,
                    arcade.color.BLACK,
                    12,
                    anchor_x="center",
                    anchor_y="center"
                )

                # Draw up to 4 sprites inside the tile using a temporary SpriteList
                tile_sprites = tile["sprites"]
                if tile_sprites:
                    offsets = [(-15, 10), (15, 10), (-15, -10), (15, -10)]
                    sprite_list = arcade.SpriteList()
                    for idx, sprite in enumerate(tile_sprites[:4]):
                        ox, oy = offsets[idx]
                        sprite.center_x = cx + ox
                        sprite.center_y = cy + oy
                        sprite_list.append(sprite)
                    sprite_list.draw()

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
    window = MyGame()

    # Example: Add sprites based on names
    names_to_add = [
        "Mordor", "Mordor", "Mordor", "Mordor", 
        "Rohan", 'Gondor', 'Fangorn', 'Dagorlad', 'Mirkwood',
        'The Shire', 'The Shire', 'The Shire', 'The Shire',
        'Rhudaur', 'Arthedain', 'Eregion', 'Cardolan', 'Endewaith'
        ]
    window.add_sprites_by_name(names_to_add)

    arcade.run()


if __name__ == "__main__":
    main()
