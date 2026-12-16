package com.cropa.view;

// JUnit: the checks the tests use, and the annotations.
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

// No window: the title screen draws on a RecordingCanvas.
/** Tests for {@link TitleScene}. */
class TitleSceneTest {

    //-------------------- FIELDS --------------------
    // The world of the game: 560 x 320, its middle at x 280.
    private static final Bounds WORLD = new Bounds(0, 0, 560, 320);
    private RecordingCanvas canvas;

    //-------------------- HELPERS --------------------
    @BeforeEach
    void newCanvas() {
        canvas = new RecordingCanvas();
    }

    // The position of the first recorded call that contains the text, -1 if none.
    private int indexOf(String text) {
        for (int i = 0; i < canvas.calls.size(); i++) {
            if (canvas.calls.get(i).contains(text)) {
                return i;
            }
        }
        return -1;
    }

    private boolean drew(String text) {
        return indexOf(text) >= 0;
    }

    //-------------------- AT LAUNCH --------------------
    // Asked by Axel: the full title over the farm darkened. The veil first, then the three lines, 22 px apart,
    // centred on x 280, then the invitation to click.
    @Test
    void theLaunchShowsTheFullTitle() {
        new TitleScene(WORLD, true).render(canvas);

        assertTrue(canvas.calls.get(0).startsWith("veil "));
        assertTrue(drew("centered Un vieil homme riche a volé l'urne de ma défunte femme, 280.0 290.0"));
        assertTrue(drew("centered je compte la racheter en vendant mes récoltes 280.0 268.0"));
        assertTrue(drew("centered mais des monstres attaquent ma plantation. 1 280.0 246.0"));
        assertTrue(drew("centered > Cliquer pour jouer < 280.0 95.0"));
    }

    // Asked by Axel: M. Chmunks with the urn between Hugo and Alexis, all facing the player, their feet on y 150.
    // The urn comes after M. Chmunks: it is drawn in front of him.
    @Test
    void chmunksHoldsTheUrnBetweenHisHenchmen() {
        new TitleScene(WORLD, true).render(canvas);

        assertTrue(drew("sprite " + SpriteCatalog.HUGO_FRONT + " " + new Bounds(195, 150f - 42f * 2 / 56, 42, 42)));
        assertTrue(drew("sprite " + SpriteCatalog.CHMUNKS_FRONT + " " + new Bounds(258, 150f - 44f * 2 / 32, 44, 44)));
        assertTrue(drew("sprite " + SpriteCatalog.ALEXIS_FRONT + " " + new Bounds(323, 150f - 42f * 3 / 56, 42, 42)));
        assertTrue(indexOf("sprite " + SpriteCatalog.URN) > indexOf("sprite " + SpriteCatalog.CHMUNKS_FRONT));
    }

    //-------------------- THE CLICK --------------------
    // A click anywhere closes it and is used for nothing else; then nothing is drawn, and the clicks go to the game.
    @Test
    void aClickAnywhereClosesIt() {
        TitleScene scene = new TitleScene(WORLD, true);

        assertTrue(scene.handleClick());
        assertFalse(scene.isVisible());
        assertFalse(scene.handleClick());
        scene.render(canvas);
        assertTrue(canvas.calls.isEmpty());
    }

    // After "Rejouer", the new game starts right away: the title screen is never shown.
    @Test
    void hiddenAfterReplay() {
        TitleScene scene = new TitleScene(WORLD, false);
        scene.render(canvas);

        assertFalse(scene.isVisible());
        assertFalse(scene.handleClick());
        assertTrue(canvas.calls.isEmpty());
    }
}
