package com.cropa.view;

// Crop: the model, asked for its stage and whether it is ripe.
import com.cropa.model.world.Crop;

// An enum: a crop is in one of three states for the player, whatever its number of stages (2 for the carrot, 4 for
// the pumpkin). Asked by Axel on day 10: red for a seed, orange while it grows, green once ripe, so the player sees
// at a glance what is worth selling. The same state gives the word of the shop panel and the color of the dot on the
// field (GrowthRenderer): both always agree.
/**
 * The growth of a crop as the player sees it: a seed, growing, or ripe.
 */
public enum Growth {
    /** Stage 0: just planted. */
    SEED("graine", TextStyle.SEED),
    /** Between the first stage and the last one. */
    GROWING("en pousse", TextStyle.GROWING),
    /** The last stage: sold at its full price. */
    RIPE("mûre", TextStyle.RIPE);

    //-------------------- FIELDS --------------------
    // The word of the shop panel, in French: what the player reads. The color of the word and of the dot.
    private final String label;
    private final TextStyle style;

    //-------------------- CONSTRUCTOR --------------------
    // Called once per value, when the enum is loaded.
    Growth(String label, TextStyle style) {
        this.label = label;
        this.style = style;
    }

    //-------------------- QUERIES --------------------
    // Ripe first: a crop with a single stage would be both stage 0 and ripe, and it can be sold at its full price.
    /**
     * Returns the growth of a crop.
     *
     * @param crop the crop to look at
     * @return {@link #RIPE} at its last stage, {@link #SEED} at stage 0, {@link #GROWING} in between
     */
    public static Growth of(Crop crop) {
        if (crop.isMature()) {
            return RIPE;
        }
        return crop.getStage() == 0 ? SEED : GROWING;
    }

    /**
     * Returns the word shown in the shop panel.
     *
     * @return "graine", "en pousse" or "mûre"
     */
    public String getLabel() {
        return label;
    }

    /**
     * Returns the color of the word and of the dot.
     *
     * @return {@link TextStyle#SEED}, {@link TextStyle#GROWING} or {@link TextStyle#RIPE}
     */
    public TextStyle getStyle() {
        return style;
    }
}
