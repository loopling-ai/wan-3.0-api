"""Wan 3.0 from images and a video it follows. Needs LOOPLING_API_KEY and the requests package.

Up to 20 references: 10 images, 5 videos and 5 sounds, each a public http(s) URL. Videos and sounds run 1-15 s each,
15 s in all of each kind; a sound needs an image or a video beside it. Images and sounds add nothing to the price. A
reference video's seconds bill at the same price as the clip's.
The files here are ones we host (two images and a 4-second clip): put your own links in their place.
"""
import os
import time

import requests

API = "https://loopling.ai/v1/video/generations"
HEADERS = {"Authorization": f"Bearer {os.environ['LOOPLING_API_KEY']}"}

res = requests.post(
    API,
    headers=HEADERS,
    json={
        "model": "wan-3.0",
        "prompt": "The hot-air balloon in the first image drifts along the sea cliff in the second, with the camera move of the clip",
        "reference_image_urls": [
            "https://raw.githubusercontent.com/loopling-ai/comfyui-loopling-video/main/docs/references/balloon.webp",
            "https://raw.githubusercontent.com/loopling-ai/comfyui-loopling-video/main/docs/references/sea-cliff.webp",
        ],
        "reference_video_urls": ["https://raw.githubusercontent.com/loopling-ai/muse-video-2-api/main/assets/muse-video-2-balloon-sea-cliff.mp4"],
        "aspect_ratio": "16:9",
        "resolution": "720p",
        "duration": 4,
    },
)
res.raise_for_status()
generation_id = res.json()["id"]
print("Submitted", generation_id)

while True:
    poll = requests.get(f"{API}/{generation_id}", headers=HEADERS)
    if poll.status_code >= 429:  # on a 429 or a 5xx, read again
        time.sleep(5)
        continue
    poll.raise_for_status()
    gen = poll.json()
    if gen["status"] == "succeeded":
        break
    if gen["status"] in ("failed", "cancelled"):
        raise RuntimeError((gen.get("error") or {}).get("message", gen["status"]))
    time.sleep(5)

with open("balloon.mp4", "wb") as f:
    f.write(requests.get(gen["video"]["url"]).content)
