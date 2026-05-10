import requests
import os
import subprocess
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("NASA_API_KEY")

def get_apod():
	url = "https://api.nasa.gov/planetary/apod"
	apikey = {"api_key":API_KEY}
	
	response = requests.get(url, params=apikey)
	response.raise_for_status()

	data = response.json()
	
	return data

def download_image(url, save_path):
	response = requests.get(url)
	response.raise_for_status()

	with open(save_path, "wb") as f:
		f.write(response.content)

	print(f"Image saved to {save_path}")

def set_wallpaper(image_path):
    script = f'tell application "System Events" to tell every desktop to set picture to "{image_path}"'
    subprocess.run(["osascript", "-e", script])
    subprocess.run(["killall", "Dock"])
    print("Wallpaper set!")
	
if __name__ == "__main__":
	nasa_response = get_apod()
	
	if nasa_response["media_type"] == "image":
		image_url = nasa_response["hdurl"]
		date = nasa_response["date"]
		save_path = os.path.expanduser(f"~/Pictures/NASA/apod_{date}.jpg")
		download_image(image_url, save_path)
		set_wallpaper(save_path)
	else:
		print("Today's APOD is a video, not an image.")
