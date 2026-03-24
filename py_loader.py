################################################
# Credit: https://appdividend.com/how-to-download-video-from-url-with-python/
################################################

import subprocess
import os

# Creating a custom function
def download_video_ffmpeg(url, save_path):
    try:
        # Ensuring the directory exists
        os.makedirs(os.path.dirname(save_path), exist_ok=True)

        # FFmpeg command to download video
        command = [
            'ffmpeg',
            '-i', url,
            '-c', 'copy',
            save_path
        ]

        # Running the FFmpeg command
        subprocess.run(command, check=True)
        print(f"Video downloaded successfully and saved to {save_path}")

    # Catching and print the exceptions
    except FileNotFoundError as e:
        print(
            f"Error: {e}. Ensure FFmpeg is installed and available in your PATH.")
    except subprocess.CalledProcessError as e:
        print(f"Error downloading video: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    # Calling the custom function
    video_url = 'https://streaming.cinestar.de/videos_sortiert_2018/ci/CIN_11_26_Ostern_Leinwandspot_Export_PREVIEW_1__large.mp4Y'
    save_path = './videos/ffmpeg_video.mp4'

    download_video_ffmpeg(video_url, save_path)