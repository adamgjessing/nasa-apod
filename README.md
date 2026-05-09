# NASA Astronomy Picture of the Day — Wallpaper Setter

A Python script that hits the NASA Astronomy Picture of the Day (APOD) API and automatically sets the daily image as your Mac wallpaper.

## How It Works

**NASA APOD API → Python → Download Image → Set as Wallpaper**

Each run fetches today's astronomy photo, saves it locally, and updates your desktop background automatically.

## Setup

1. Get a free API key at [https://api.nasa.gov](https://api.nasa.gov)

2. Install dependencies:
```bash
pip3 install requests python-dotenv
```

3. Create a `.env` file in the project root:
```
NASA_API_KEY=your_api_key_here
```

4. Create the save directory:
```bash
mkdir -p ~/Pictures/NASA
```

5. Run the script:
```bash
python3 apod.py
```

## Notes

- Only runs when today's APOD is an image (some days NASA posts a video — the script will let you know)
- Requires macOS (uses AppleScript via `osascript` to set the wallpaper)
- Each run overwrites the previous wallpaper image

## Data Source

All images sourced from the [NASA APOD API](https://api.nasa.gov) — a free, publicly available API providing daily astronomy images and data.
