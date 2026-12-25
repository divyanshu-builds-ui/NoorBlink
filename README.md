# NoorBlink

A photograph blinks in colored zeros and ones. Made by Divyanshu Kumar with Python, NumPy and Pillow.

## Watching on a phone

Turn your phone sideways after the opening animation. Tap the profile icon beside Run for the story behind NoorBlink and links to my work. Tap **Run** to watch the animation or **← Code** to return to the editor. Running modified code shows a BlinkError at the first changed line. Choose **Reset** and **Reset file** to restore the original, or **Cancel** to keep your edits.

Use the file menu in the [playground](index.html) to read the complete browser script or the bundled NoorBlink.py source. Run always previews the original JavaScript animation. Choose **noor-eyes.jpg** to preview the photo and tap **Download** to save it. Switching files keeps your edits until you reload. The red Reset button appears only after a change. Edited text stays in your browser and is never executed. You can also [watch the MP4](NoorBlink.mp4).

The vertical video shows two loops rendered from the same eye animation and binary grid as the terminal version. The export uses a larger grid height, brighter digits and a title for phone screens.

## Run it live on a computer

Save [NoorBlink.py](NoorBlink.py) and open a terminal in its folder. Use Python 3.10 or newer and a terminal with true color support, such as Windows Terminal or the VS Code terminal.

```sh
python -m pip install numpy "Pillow>=10.1"
python NoorBlink.py
```

Maximize the terminal and reduce the font size to fit about 120 columns and 35 rows. Press **Ctrl+C** to stop. If you see escape codes, run the command in a terminal instead of an output panel. On macOS or Linux, use python3 if needed.

## How the blink works

The script embeds a still photo. Curves trace the eyelids, and Python moves the lids, gaze and hair over a 6.4-second cycle. Each grid cell gets a digit and a color based on the animated portrait. The coordinates are specific to this photo.

## Export and share

To rebuild the silent 1080 x 1920 video, run these commands in the project folder. The export replaces NoorBlink.mp4.

```sh
python -m pip install imageio-ffmpeg
python export_reel.py
```

For the interactive link, publish just index.html on a static website and share its public page URL in your bio.

## License

Copyright 2026 Divyanshu Kumar. The code is licensed under [Apache 2.0](LICENSE). The source photograph is separate from the code license.
