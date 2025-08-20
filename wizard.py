import arcade

# --- Constants ---
SCREEN_WIDTH = 400
SCREEN_HEIGHT = 300
SCREEN_TITLE = "Idle Animation Example"

SPRITE_SCALING = 3.0
SPRITE_SHEET = "wizard_spritesheet.png"  # replace with your sprite sheet file
SPRITE_WIDTH = 32
SPRITE_HEIGHT = 32
SPRITE_COLUMNS = 4  # number of frames in the sheet
SPRITE_COUNT = 4

ANIMATION_SPEED = 0.2  # seconds per frame


class IdleAnimationDemo(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
        arcade.set_background_color(arcade.color.DARK_SLATE_GRAY)

        self.sprite = None
        self.sprites_list = None

        # Animation state
        self.current_frame = 0
        self.time_since_last_frame = 0.0

    def setup(self):
        # Load the spritesheet and slice textures
        sheet = arcade.load_spritesheet(SPRITE_SHEET)
        textures = sheet.get_texture_grid(
            size=(SPRITE_WIDTH, SPRITE_HEIGHT),
            columns=SPRITE_COLUMNS,
            count=SPRITE_COUNT,
        )

        # Create sprite with first frame
        self.sprite = arcade.Sprite(scale=SPRITE_SCALING)
        self.sprite.texture = textures[0]
        self.sprite.textures = textures

        self.sprite.center_x = SCREEN_WIDTH // 2
        self.sprite.center_y = SCREEN_HEIGHT // 2

        self.sprites_list = arcade.SpriteList()
        self.sprites_list.append(self.sprite)

    def on_draw(self):
        self.clear()
        self.sprites_list.draw()

    def on_update(self, delta_time: float):
        # Update animation timer
        self.time_since_last_frame += delta_time
        if self.time_since_last_frame >= ANIMATION_SPEED:
            self.time_since_last_frame = 0.0
            self.current_frame = (self.current_frame + 1) % len(self.sprite.textures)
            self.sprite.set_texture(self.current_frame)


def main():
    window = IdleAnimationDemo()
    window.setup()
    arcade.run()


if __name__ == "__main__":
    main()
