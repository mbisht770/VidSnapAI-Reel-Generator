
import os
import time
import subprocess
from text_to_audio import text_to_speech_file


def text_to_audio(folder):
    print("TTA -", folder)

    desc_path = f"user_uploads/{folder}/desc.txt"

    if not os.path.exists(desc_path):
        print("desc.txt not found for", folder)
        return False

    with open(desc_path) as f:
        text = f.read()

    audio_path = f"user_uploads/{folder}/audio.mp3"
    if not os.path.exists(audio_path):
        text_to_speech_file(text, folder)

    return True


def create_reel(folder):
    base = f"user_uploads/{folder}"
    input_txt = f"{base}/input.txt"
    audio_mp3 = f"{base}/audio.mp3"

    if not os.path.exists(input_txt):
        print("input.txt not ready for", folder)
        return False

    if not os.path.exists(audio_mp3):
        print("audio.mp3 not ready for", folder)
        return False

    os.makedirs("static/reels", exist_ok=True)

    command = (
        f'ffmpeg -f concat -safe 0 '
        f'-i {input_txt} '
        f'-i {audio_mp3} '
        f'-vf "scale=1080:1920:force_original_aspect_ratio=decrease,'
        f'pad=1080:1920:(ow-iw)/2:(oh-ih)/2:black" '
        f'-c:v libx264 -c:a aac -shortest -r 30 -pix_fmt yuv420p '
        f'static/reels/{folder}.mp4'
    )

    subprocess.run(command, shell=True)
    print("CR -", folder)
    return True


if __name__ == "__main__":

    if not os.path.exists("done.txt"):
        open("done.txt", "w").close()

    while True:
        print("Processing queue...")

        with open("done.txt") as f:
            done_folders = {line.strip() for line in f}

        for folder in os.listdir("user_uploads"):

            if folder in done_folders:
                continue

            audio_ready = text_to_audio(folder)
            if not audio_ready:
                continue

            reel_ready = create_reel(folder)
            if not reel_ready:
                continue

            with open("done.txt", "a") as f:
                f.write(folder + "\n")

        time.sleep(4)
