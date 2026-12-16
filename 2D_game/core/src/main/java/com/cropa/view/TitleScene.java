package com.cropa.view;

// No import: Canvas, Bounds and Figure are in this package.
// No interface: the title screen does not listen to the session. It is shown before the game starts, and only a click
// closes it. No libGDX: it draws through Canvas.
/**
 * The title screen, over the farm darkened: the full title of the game, M. Chmunks holding the urn between Hugo and
 * Alexis, and "Cliquer pour jouer". A click anywhere closes it, and the game starts.
 */
public class TitleScene {

    //-------------------- CONSTANTS --------------------
    // The full title (regles_du_jeu.md, §1), cut in three lines: in one line, it would be about 970 px wide in the
    // 560 px world. The longest line is 368 px in the HUD font.
    private static final String[] TITLE = {
        "Un vieil homme riche a volé l'urne de ma défunte femme,",
        "je compte la racheter en vendant mes récoltes",
        "mais des monstres attaquent ma plantation. 1",
    };
    private static final String PLAY = "> Cliquer pour jouer <";
    // Darker than the deepest night (NightRenderer: 0.5), lighter than the end screen (0.85): the farm stays visible.
    private static final float VEIL_OPACITY = 0.6f;
    // Heights from the bottom of the world; the y of a text is its top. The font is 18 px a line: 22 px between lines.
    private static final float TITLE_TOP = 290f;
    private static final float LINE_SPACING = 22f;
    private static final float GROUND = 150f;
    private static final float PLAY_TOP = 95f;
    // From the middle of one figure to the middle of the next.
    private static final float SPACING = 64f;
    // The urn M. Chmunks holds: in front of him, a little above his feet.
    private static final float HELD_HEIGHT = 8f;

    //-------------------- FIELDS --------------------
    // The whole world, covered by the veil; its middle, where the scene is centred.
    private final Bounds world;
    private final float centerX;
    // true until the first click: then nothing is drawn and the clicks go to the game.
    private boolean visible;

    //-------------------- CONSTRUCTOR --------------------
    // Called once by GameScreen.show(), with the same world as the night veil. visible: true at launch, false after
    // "Rejouer", which starts the new game right away.
    /**
     * Creates the title screen.
     *
     * @param world the whole world, in world pixels
     * @param visible true to show it until the first click, false to never show it
     */
    public TitleScene(Bounds world, boolean visible) {
        this.world = world;
        this.visible = visible;
        centerX = world.x() + world.width() / 2;
    }

    //-------------------- STATE --------------------
    // Read by GameScreen on every frame: while the title is shown, the game does not move forward.
    /**
     * Tells whether the title screen is shown.
     *
     * @return true until the first click
     */
    public boolean isVisible() {
        return visible;
    }

    //-------------------- CLICKS --------------------
    // Called by GameScreen on every click, first. "Cliquer pour jouer": anywhere, so no position is needed.
    /**
     * Closes the title screen if it is shown.
     *
     * @return true if the click closed it, and must reach nothing else; false if it was already closed
     */
    public boolean handleClick() {
        if (!visible) {
            return false;
        }
        visible = false;
        return true;
    }

    //-------------------- DRAWING --------------------
    // Called on every frame by GameScreen, after the farm and instead of the HUD. The veil darkens the farm, then the
    // three lines of the title, 22 px apart; Hugo on the left, M. Chmunks in the middle with the urn drawn after him,
    // so in front of him, Alexis on the right, all facing the player; then the invitation to click.
    /**
     * Draws the title screen if it is shown, nothing otherwise.
     *
     * @param canvas where to draw
     */
    public void render(Canvas canvas) {
        if (!visible) {
            return;
        }
        canvas.drawNightVeil(world, VEIL_OPACITY);
        for (int line = 0; line < TITLE.length; line++) {
            canvas.drawCenteredText(TITLE[line], centerX, at(TITLE_TOP - line * LINE_SPACING));
        }
        Figure.HUGO_FRONT.stand(canvas, centerX - SPACING, at(GROUND));
        Figure.CHMUNKS_FRONT.stand(canvas, centerX, at(GROUND));
        Figure.URN.stand(canvas, centerX, at(GROUND + HELD_HEIGHT));
        Figure.ALEXIS_FRONT.stand(canvas, centerX + SPACING, at(GROUND));
        canvas.drawCenteredText(PLAY, centerX, at(PLAY_TOP));
    }

    //-------------------- INTERNALS --------------------
    // A height of the scene, counted from the bottom of the world.
    private float at(float height) {
        return world.y() + height;
    }
}
