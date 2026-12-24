# NoorBlink

NoorBlink creates a blinking animated GIF from an image included in the script. You do not need a separate image file.

## What you need

Python 3 and the `NoorBlink.py` file. You'll also install NumPy and Pillow below.

## Make the GIF

### 1. Install Python

If needed, install Python 3 from https://www.python.org/downloads/. On Windows, select "Add Python to PATH" during installation.

### 2. Put the script in a folder

Save `NoorBlink.py` in a folder. Keep the whole file, including the long image data inside it.

### 3. Open a terminal

In VS Code, choose File > Open Folder and open your folder. Then choose Terminal > New Terminal.

On Windows, you can also open the folder in File Explorer, type `cmd` in its address bar, and press Enter.

### 4. Check Python

Type this in the terminal and press Enter:

```
python --version
```

You should see a Python 3 version. If not, check your installation and PATH.

### 5. Install the packages

Run this command and wait for the installation to finish:

```
python -m pip install numpy pillow
```

### 6. Create the GIF

In the same terminal, run:

```
python NoorBlink.py
```

Wait for the script to finish. Open `NoorBlink.gif` in the same folder to see the animation.

Running it again replaces the GIF. Rename or copy it first if you want to keep the earlier result.

## How it works

The script reads the embedded image, makes frames with moving eyes and a blink, and adds a grid of colored 0s and 1s. It then combines the frames into a looping GIF.

The image and eye positions are built into the script. A different image would require changes to the image dimensions and eye coordinates in the code.

## Troubleshooting

If a module is missing, rerun the installation command from step 5 using the same Python you use to run the script.

If the script is not found, check that the terminal is open in the folder containing `NoorBlink.py`.

## License

Apache License 2.0. See [LICENSE](LICENSE).

Copyright 2026 Divyanshu Kumar
