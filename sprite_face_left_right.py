"""
Sprite Facing Left or Right
Face left or right depending on our direction

Simple program to show basic sprite usage.

Artwork from https://kenney.nl

If Python and Arcade are installed, this example can be run from the command line with:
python -m arcade.examples.sprite_face_left_or_right
"""

import arcade
import random

SPRITE_SCALING = 0.5

WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720
WINDOW_TITLE = "Sprite Face Left or Right Example"

MOVEMENT_SPEED = 5

# Index of textures, first element faces left, second faces right
TEXTURE_LEFT = 0
TEXTURE_RIGHT = 1


class Player(arcade.Sprite):

    def __init__(self, left_texture, right_texture):
        super().__init__(left_texture, scale=SPRITE_SCALING)
        self.textures.append(right_texture)

    def update(self, delta_time: float = 1/60):
        self.center_x += self.change_x
        self.center_y += self.change_y

        # Figure out if we should face left or right
        if self.change_x < 0:
            self.texture = self.textures[TEXTURE_LEFT]
        elif self.change_x > 0:
            self.texture = self.textures[TEXTURE_RIGHT]


class GameView(arcade.View):
    def __init__(self):
        # Call the parent class initializer
        super().__init__()

        # Variables that will hold sprite lists
        self.player_sprite_list = None

        # Set up the player info
        self.gandalf_sprite = None

        # Set the background color
        self.background_color = arcade.color.AMAZON

        # Textures for left and right facing sprites
        self.gandalf_left = arcade.load_texture("sprite-gandalf.jpg")#":resources:images/enemies/bee.png"
        self.gandalf_right = self.gandalf_left.flip_left_right()
        self.balrog_left = arcade.load_texture("sprite-balrog.png")#":resources:images/enemies/bee.png"
        self.balrog_right = self.balrog_left.flip_left_right()
        #self.third_texture = arcade.load_texture("sprite-gandalf-2.jpg")
        
        # Track current facing direction
        self.facing_right = False
        self.A = False
        
        # Schedule the flip function ever second    
        arcade.schedule(self.flip_direction, 1.0)
    
    @staticmethod
    def random_one_or_two():
        return random.choice([1,2])
        
    def flip_direction(self, delta_time: float):
        """ Flip the direction of the sprite every second """
        if self.A:
        #if GameView.random_one_or_two() == 1:
            self.gandalf_sprite.texture = self.gandalf_left
            self.balrog_sprite.texture = self.balrog_left
        else:
            self.gandalf_sprite.texture = self.gandalf_right
            self.balrog_sprite.texture = self.balrog_right
        #self.facing_right = not self.facing_right
        self.A = not self.A
        

    def setup(self):
        """ Set up the game and initialize the variables. """

        # Sprite lists
        self.player_sprite_list = arcade.SpriteList()

        # Set up the player
        self.gandalf_sprite = Player(self.gandalf_left, self.gandalf_right)
        self.gandalf_sprite.center_x = WINDOW_WIDTH / 2
        self.gandalf_sprite.center_y = WINDOW_HEIGHT / 2
        self.player_sprite_list.append(self.gandalf_sprite)
        
        self.balrog_sprite = Player(self.balrog_left, self.balrog_right)
        self.balrog_sprite.center_x = WINDOW_WIDTH / 2 + 200
        self.balrog_sprite.center_y = WINDOW_HEIGHT / 2
        self.player_sprite_list.append(self.balrog_sprite)

    def on_draw(self):
        """
        Render the screen.
        """
        # Clear the screen with the configured background color
        self.clear()

        # Draw all the sprites.
        self.player_sprite_list.draw()

    def on_update(self, delta_time):
        """ Movement and game logic """
        # Call update on all sprites (The sprites don't do much in this
        # example though.)
        self.player_sprite_list.update(delta_time)
        
    def foo(self, modifiers):
        """ Handle modifier keys """
        pass

    # def on_key_press(self, key, modifiers):
    #     """Called whenever a key is pressed. """

    #     if key in (arcade.key.UP, arcade.key.W):
    #         self.player_sprite.change_y = MOVEMENT_SPEED
    #     elif key in (arcade.key.DOWN, arcade.key.S):
    #         self.player_sprite.change_y = -MOVEMENT_SPEED
    #     elif key in (arcade.key.LEFT, arcade.key.A):
    #         self.player_sprite.change_x = -MOVEMENT_SPEED
    #     elif key in (arcade.key.RIGHT, arcade.key.D):
    #         self.player_sprite.change_x = MOVEMENT_SPEED
    #     elif key == arcade.key.ESCAPE:
    #         arcade.close_window()

    # def on_key_release(self, key, modifiers):
    #     """Called when the user releases a key. """

    #     if key in (arcade.key.UP, arcade.key.DOWN, arcade.key.W, arcade.key.S):
    #         self.player_sprite.change_y = 0
    #     elif key in (arcade.key.LEFT, arcade.key.RIGHT, arcade.key.A, arcade.key.D):
    #         self.player_sprite.change_x = 0


def main():
    """ Main function """
    # Create a window class. This is what actually shows up on screen
    window = arcade.Window(WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE)

    # Create and setup the GameView
    game = GameView()
    game.setup()

    # Show GameView on screen
    window.show_view(game)

    # Start the arcade game loop
    arcade.run()


if __name__ == "__main__":
    main()