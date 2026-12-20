package ca.mrnight.syncfm;

/**
 * The Phonon essentials, file by file — the table
 * PhononVoice's downloader and presence checks read.
 * Measured on this machine 2026-12-19 from the pinned
 * Hugging Face revisions themselves (the same bytes
 * the ear test's runtime loaded):
 *
 *   gradium/phonon-31m-en @ 92741c5b07d085ff840e26fea8ce43110b87852f
 *   gradium/phonon-voices @ 48cc4f312168a83651a71485b58640f09ad4bc36
 *
 * The checkpoint is the q8 GGUF layout upstream's own
 * download recipe names (ptts-ffi README §2): the
 * runtime takes model.q8.gguf over model.safetensors
 * when both are present, and the GGUF is the smaller
 * file by 38 MB. Harper is the catalogue voice file,
 * registered with the runtime by path at load.
 *
 * Each row: path inside the model folder, exact byte
 * size, source repo ("model" or "voices").
 */
public class PhononFiles {

    public static final String MODEL_REPO =
            "https://huggingface.co/gradium/phonon-31m-en/resolve/"
            + "92741c5b07d085ff840e26fea8ce43110b87852f/";
    public static final String VOICES_REPO =
            "https://huggingface.co/gradium/phonon-voices/resolve/"
            + "48cc4f312168a83651a71485b58640f09ad4bc36/";

    /** Harper's catalogue id — her file's name and the
     *  name she is registered under with the runtime. */
    public static final String HARPER_ID = "4SZHfMpw-p46Ywgs";
    public static final String HARPER_NAME = "Harper";
    public static final String HARPER_REL = "voices/" + HARPER_ID + ".safetensors";

    public static final String[][] FILES = {
            {"config.json", "4634", "model"},
            {"tokenizer.json", "277967", "model"},
            {"model.q8.gguf", "64512352", "model"},
            {"default-voice.safetensors", "256136", "model"},
            {HARPER_REL, "256136", "voices"},
    };

    /** The whole essentials set, bytes: 65,307,225. */
    public static final long TOTAL_BYTES = 65307225L;

    private PhononFiles() {
    }
}
