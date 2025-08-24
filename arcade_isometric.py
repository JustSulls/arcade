"""
Isometric 4x4 Grid with Static Custom Text + Sprites + 3D Height Effect
"""
import arcade

# Grid settings
ROW_COUNT = 4
COLUMN_COUNT = 4

# Tile size
TILE_WIDTH = 200
TILE_HEIGHT = 100
TILE_HEIGHT_3D = 30   # "height" of the prism effect

SCREEN_WIDTH = 900
SCREEN_HEIGHT = 600

# Place names for tiles (row-major order)
PLACE_NAMES = [
    'The Shire', 'Cardolan', 'Endewaith', 'Gap of Rohan',
    'Arthedain', 'Eregion', 'Moria', 'Rohan',
    'Rhudaur', 'Misty Mountains', 'Fangorn', 'Gondor',
    'The High Pass', 'Mirkwood', 'Dagorlad', 'Mordor'
]

HEART_CARDS = [
    ":resources:images/cards/cardHearts2.png",
    ":resources:images/cards/cardHearts3.png",
    ":resources:images/cards/cardHearts4.png",
    ":resources:images/cards/cardHearts5.png",
    ":resources:images/cards/cardHearts6.png",
    ":resources:images/cards/cardHearts7.png",
    ":resources:images/cards/cardHearts8.png",
    ":resources:images/cards/cardHearts9.png",
    ":resources:images/cards/cardHearts10.png"
]
SPADE_CARDS = [
    ":resources:images/cards/cardSpades2.png",
    ":resources:images/cards/cardSpades3.png",
    ":resources:images/cards/cardSpades4.png",
    ":resources:images/cards/cardSpades5.png",
    ":resources:images/cards/cardSpades6.png",
    ":resources:images/cards/cardSpades7.png",
    ":resources:images/cards/cardSpades8.png",
    ":resources:images/cards/cardSpades9.png",
    ":resources:images/cards/cardSpades10.png"
]

# CARD_MAPPING = {
#     "The Shire": ":resources:images/cards/cardHearts2.png",
#     "Cardolan": ":resources:images/cards/cardHearts3.png",
#     "Endewaith": ":resources:images/cards/cardHearts4.png",
#     "Gap of Rohan": ":resources:images/cards/cardHearts5.png",
#     "Arthedain": ":resources:images/cards/cardHearts6.png",
#     "Eregion": ":resources:images/cards/cardHearts7.png",
#     "Moria": ":resources:images/cards/cardHearts8.png",
#     "Rohan": ":resources:images/cards/cardHearts9.png",
#     "Rhudaur": ":resources:images/cards/cardHearts10.png",

#     "Misty Mountains": ":resources:images/cards/cardSpades2.png",
#     "Fangorn": ":resources:images/cards/cardSpades3.png",
#     "Gondor": ":resources:images/cards/cardSpades4.png",
#     "The High Pass": ":resources:images/cards/cardSpades5.png",
#     "Mirkwood": ":resources:images/cards/cardSpades6.png",
#     "Dagorlad": ":resources:images/cards/cardSpades7.png",
#     "Mordor": ":resources:images/cards/cardSpades8.png",
#     # Two extra places get the last two cards:
#     "Mordor": ":resources:images/cards/cardSpades9.png",
#     "The Shire": ":resources:images/cards/cardSpades10.png",
# }

CARD_MAPPING = {
    "The Shire": [
        ":resources:images/cards/cardHearts2.png",
        ":resources:images/cards/cardSpades10.png",
    ],
    "Mordor": [
        ":resources:images/cards/cardSpades8.png",
        ":resources:images/cards/cardSpades9.png",
    ],
    "Rohan": [
        ":resources:images/cards/cardHearts9.png",
    ]
    # ...etc
}


class MyGame(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, "Isometric Grid with Text + Sprites + 3D")
        arcade.set_background_color(arcade.color.ARTICHOKE)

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

    # def add_sprites_by_name(self, name_list):
    #     """Add a red gem to each matching tile name (max 4 per tile)."""
    #     for name in name_list:
    #         found = False
    #         for row in range(ROW_COUNT):
    #             for col in range(COLUMN_COUNT):
    #                 tile = self.grid[row][col]
    #                 if tile["text"] == name:
    #                     if len(tile["sprites"]) < 4:
    #                         sprite = arcade.Sprite(":resources:images/items/gemRed.png", scale=0.5)
    #                         tile["sprites"].append(sprite)
    #                     found = True
    #                     break
    #             if found:
    #                 break

    def add_card_sprites(self, place_mapping):
        """
        Add one or more card sprites to each place.
        place_mapping: dict[str, list[str]]
        """
        for place, textures in place_mapping.items():
            for row in range(ROW_COUNT):
                for col in range(COLUMN_COUNT):
                    tile = self.grid[row][col]
                    if tile["text"] == place:
                        for texture in textures:
                            if len(tile["sprites"]) < 4:
                                sprite = arcade.Sprite(texture, scale=0.5)
                                tile["sprites"].append(sprite)
                        break



    def draw_3d_tile(self, cx, cy, top_color, left_color, right_color, height):
        """Draw a single isometric prism tile at center (cx, cy)."""
        # Top diamond
        top = [
            (cx, cy + TILE_HEIGHT // 2),      # top
            (cx + TILE_WIDTH // 2, cy),       # right
            (cx, cy - TILE_HEIGHT // 2),      # bottom
            (cx - TILE_WIDTH // 2, cy),       # left
        ]
        # Extrusion goes downward on screen: y - height
        bottom = [(x, y - height) for (x, y) in top]

        # Sides first (so tops of nearer tiles can cover them)
        # Left face: left edge to bottom-left
        left_face = [top[3], top[2], bottom[2], bottom[3]]
        arcade.draw_polygon_filled(left_face, left_color)
        arcade.draw_polygon_outline(left_face, arcade.color.BLACK, 1)

        # Right face: right edge to bottom-right
        right_face = [top[1], top[2], bottom[2], bottom[1]]
        arcade.draw_polygon_filled(right_face, right_color)
        arcade.draw_polygon_outline(right_face, arcade.color.BLACK, 1)

        # Top last
        arcade.draw_polygon_filled(top, top_color)
        arcade.draw_polygon_outline(top, arcade.color.BLACK, 2)

    def on_draw(self):
        self.clear()

        # --- Correct painter's order: back (largest row+col) -> front (smallest) ---
        draw_order = [(r, c) for r in range(ROW_COUNT) for c in range(COLUMN_COUNT)]
        # Sort by diagonal depth: larger (r+c) first; tie-break by row (smaller row first)
        draw_order.sort(key=lambda rc: (-(rc[0] + rc[1]), rc[0], rc[1]))

        for row, col in draw_order:
            cx, cy = self.grid_to_screen(row, col)
            tile = self.grid[row][col]

            # Colors
            top_color = arcade.color.GREEN if tile["active"] else arcade.color.WHITE
            left_color = arcade.color.DARK_SLATE_GRAY
            right_color = arcade.color.SLATE_GRAY

            # Draw 3D prism
            self.draw_3d_tile(cx, cy, top_color, left_color, right_color, TILE_HEIGHT_3D)

            # Text on top face (centered)
            arcade.draw_text(
                tile["text"],
                cx, cy,
                arcade.color.BLACK,
                12,
                anchor_x="center",
                anchor_y="center"
            )

            # Draw up to 4 sprites on the top face
            if tile["sprites"]:
                # Spread in a 2x2 within the diamond
                ox = TILE_WIDTH // 8
                oy = TILE_HEIGHT // 4
                offsets = [(-ox, oy), (ox, oy), (-ox, -oy), (ox, -oy)]
                sprite_list = arcade.SpriteList()
                for idx, sprite in enumerate(tile["sprites"][:4]):
                    dx, dy = offsets[idx]
                    sprite.center_x = cx + dx
                    sprite.center_y = cy + dy
                    sprite_list.append(sprite)
                sprite_list.draw()

    def on_mouse_press(self, x, y, button, modifiers):
        """Optional: toggle tile color when clicked."""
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
    #window.add_sprites_by_name(names_to_add)
    # Example: assign each place its unique card
    window.add_card_sprites(CARD_MAPPING)

    arcade.run()


if __name__ == "__main__":
    main()
