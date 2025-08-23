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
                row_list.append({
                    "active": 0, 
                    "text": PLACE_NAMES[i],
                    "sprites": [] #new: holds up to 4 sprites
                })
                i += 1
            self.grid.append(row_list)

        # Example: put 2 sprites on "Mordor"
        s1 = arcade.Sprite(":resources:images/items/gemRed.png", scale=0.5)
        s2 = arcade.Sprite(":resources:images/items/gemGreen.png", scale=0.5)
        self.grid[0][0]["sprites"].extend([s1, s2])

        s3 = arcade.Sprite(":resources:images/items/gemBlue.png", scale=0.5)
        self.grid[0][0]["sprites"].append(s3)

        # Origin point for the grid
        self.origin_x = SCREEN_WIDTH // 2
        self.origin_y = 100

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
                ) # may want align="center"

                # Draw up to 4 sprites inside the tile using SpriteList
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

        # Suppose you want to add gems to "Mordor" twice and "Gondor" once
        names_to_add = ["Mordor", "Mordor", "Gondor"]
        self.add_sprites_by_name(names_to_add)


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
