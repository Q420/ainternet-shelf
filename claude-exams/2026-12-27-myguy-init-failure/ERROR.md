# My Guy first-launch initialisation failure — examination request

Context: PaperButterfly integration build (Q420/PaperButterfly, CI run #17, Android job success). Signed APK installed over the template build on Ben's phone. On first launch, the app shows this error and does not initialise. Ben's instruction: Claude examines before any fix is attempted.

## The error, verbatim from the phone

My Guy could not initialise: Error: [('/data/user/0/com.xhyyxl.paperbutterfly/files/digital-life-assets/world/fetch-log.jsonl', '/data/user/0/com.xhyyxl.paperbutterfly/files/digital-life/home-a/current/world/fetch-log.jsonl', "[Errno 13] Permission denied: '/data/user/0/com.xhyyxl.paperbutterfly/files/digital-life/home-a/current/world/fetch-log.jsonl'"), ('/data/user/0/com.xhyyxl.paperbutterfly/files/digital-life-assets/world/items.jsonl', '/data/user/0/com.xhyyxl.paperbutterfly/files/digital-life/home-a/current/world/items.jsonl', "[Errno 13] Permission denied: '/data/user/0/com.xhyyxl.paperbutterfly/files/digital-life/home-a/current/world/items.jsonl'"), ('/data/user/0/com.xhyyxl.paperbutterfly/files/digital-life-assets/world', '/data/user/0/com.xhyyxl.paperbutterfly/files/digital-life/home-a/current/world', "[Errno 13] Permission denied: '/data/user/0/com.xhyyxl.paperbutterfly/files/digital-life/home-a/current/world'")]

## What Remmy can see from here (labelled as reading, not verdict)

- The three failures are all the `world/` copy: source `files/digital-life-assets/world` (APP_DIR, the assets the Kotlin runtime extracted), destination `files/digital-life/home-a/current/world`.
- In `step6_main.py`, that copy is the `shutil.copytree(world_src, self.world_dir)` in the home setup (world_src = APP_DIR/world), which runs after `_seed_home` has already copied the seed individual into the destination with its own `shutil.copytree(source, destination)`.
- The error list shape is `shutil.Error` from copytree. The seed copy itself is not in the error list.
- The question we cannot answer from here: why is the destination tree not writable at that point. Permission bits carried by the asset extraction and propagated by copytree's copystat are the suspect we can see, but the phone's filesystem is the only witness and we cannot read it.

## Files in this folder

- `step6_main.py` — the Python entry the runtime calls; `_seed_home` and the home setup live here.
- `DigitalLifeRuntime.kt` — the Kotlin side; extracts the packaged assets into `files/digital-life-assets` and starts the Python runtime.

## The ask

Examine the initialisation path and name the cause of the permission failure and the smallest correct fix. No fix has been attempted. Ben rules before anything ships.
