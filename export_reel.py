"""Export two silent loops for phone playback."""
import subprocess
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from NoorBlink import binary_grid


def font(size):
    return ImageFont.load_default(size=size)


def export():
    bg = (5, 7, 16)
    canvas = Image.new("RGB", (1080, 1920), bg)
    draw = ImageDraw.Draw(canvas)
    for y, label, size, color in [
        (454, "NoorBlink", 100, "#edf4ff"),
        (555, "A photograph in zeros and ones", 40, "#98caff"),
        (1375, "python NoorBlink.py", 46, "#79e4ed"),
        (1470, "Divyanshu Kumar", 34, "#b7bcd4"),
    ]:
        draw.text((540, y), label, font=font(size), fill=color, anchor="mm")
    tiles = []
    for digit in "01":
        tile = Image.new("L", (9, 14), 30)
        ImageDraw.Draw(tile).text((4, 7), digit, font=font(13), fill=255, anchor="mm")
        tiles.append(np.asarray(tile))
    glyphs = np.array(tiles, dtype="f") / 255
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    command = [ffmpeg, "-loglevel", "error", "-y", "-f", "rawvideo",
               "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "20", "-i", "-",
               "-vf", "loop=loop=1:size=128:start=0", "-c:v", "libx264",
               "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p",
               "-movflags", "+faststart", "NoorBlink.mp4"]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as proc:
        for i in range(128):
            rgb, bits = binary_grid(i / 20, 120, 44)
            pixels = glyphs[bits.astype(int)][..., None] * rgb[:, :, None, None, :]
            strip = pixels.transpose(0, 2, 1, 3, 4).reshape(616, 1080, 3)
            canvas.paste(Image.fromarray(np.minimum(strip * 1.4 + bg, 255).astype("uint8")), (0, 652))
            proc.stdin.write(canvas.tobytes())
        proc.stdin.close()
        if proc.wait():
            raise RuntimeError("MP4 export failed")


if __name__ == "__main__":
    export()
