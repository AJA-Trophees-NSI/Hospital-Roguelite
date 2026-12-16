import arcade
import arcade.gui

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Main Menu Example"


class MainMenuView(arcade.View):
    def __init__(self):
        super().__init__()
        self.manager = arcade.gui.UIManager()

        # Create a vertical box layout to hold the title and buttons
        v_box = arcade.gui.UIBoxLayout(space_between=20)

        # Title label
        title_label = arcade.gui.UILabel(
            text="Hospital RogueLite",
            font_size=36,
            bold=True,
            text_color=arcade.color.WHITE
        )
        v_box.add(title_label)

        # Start button
        start_button = arcade.gui.UIFlatButton(text="Start The Game", width=220)
        v_box.add(start_button)

        @start_button.event("on_click")
        def on_click_start(event):
            game_view = GameView()
            game_view.setup()
            self.window.show_view(game_view)

        option_button = arcade.gui.UIFlatButton(text="Options", width=220)
        v_box.add(option_button)

        @option_button.event("on_click")
        def on_click_option(event):
            self.window.show_view(OptionsView())

        # Quit button
        quit_button = arcade.gui.UIFlatButton(text="Quit", width=220)
        v_box.add(quit_button)

        @quit_button.event("on_click")
        def on_click_quit(event):
            arcade.exit()

        # Center the vertical layout on the screen
        anchor = arcade.gui.UIAnchorLayout()
        anchor.add(child=v_box, anchor_x="center_x", anchor_y="center_y")
        self.manager.add(anchor)

    def on_show_view(self):
        self.window.background_color = arcade.color.DARK_SLATE_BLUE
        self.manager.enable()

    def on_hide_view(self):
        self.manager.disable()

    def on_draw(self):
        self.clear()
        self.manager.draw()


class GameView(arcade.View):
    def setup(self):
        # Initialize sprites, player, score, etc. here
        pass

    def on_show_view(self):
        self.window.background_color = arcade.color.BLACK

    def on_draw(self):
        self.clear()
        arcade.draw_text(
            "Game Running! Press ESC to return to menu.",
            SCREEN_WIDTH / 2,
            SCREEN_HEIGHT / 2,
            arcade.color.WHITE,
            font_size=20,
            anchor_x="center",
        )

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ESCAPE:
            self.window.show_view(MainMenuView())

class OptionsView(arcade.View):
    def __init__(self):
        super().__init__()
        self.manager = arcade.gui.UIManager()

        layout = arcade.gui.UIBoxLayout(space_between=20)
        layout.add(arcade.gui.UILabel(
            text="Options",
            font_size=36,
            text_color=arcade.color.WHITE
        ))

        back_button = arcade.gui.UIFlatButton(text="Return to menu", width=220)
        layout.add(back_button)

        @back_button.event("on_click")
        def on_click_back(event):
            self.window.show_view(MainMenuView())

        anchor = arcade.gui.UIAnchorLayout()
        anchor.add(child=layout, anchor_x="center_x", anchor_y="center_y")
        self.manager.add(anchor)

    def on_show_view(self):
        self.manager.enable()

    def on_hide_view(self):
        self.manager.disable()

    def on_draw(self):
        self.clear()
        self.manager.draw()    

def main():
    window = arcade.Window(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
    window.show_view(MainMenuView())
    arcade.run()


if __name__ == "__main__":
    main()