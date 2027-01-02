# Wan 3.0 API

loopling sells the Wan 3.0 API pay as you go, with no subscription: <!-- prices:start line model=wan-3.0 -->$0.0770 a second at 720p and $0.1540 at 1080p<!-- prices:end -->, sound on or off at the same price, <!-- prices:start below model=wan-3.0 -->23%<!-- prices:end --> below the official price. Alibaba's own API price is $0.10 and $0.20 (its International list, read January 1, 2027).

**Same model. Less per second.**
By REST API: a prompt, a first and a last frame, or up to 20 images, videos and sounds to follow in, an MP4 with sound out. One key, three calls.

[In Claude Code, Codex and Cursor](#wan-30-mcp-server-for-claude-code-codex-and-cursor) · [Get a key](https://loopling.ai/developers/keys) · [Model page](https://loopling.ai/developers/models/wan-3.0) · [Every price](https://loopling.ai/developers/pricing) · [API docs](https://loopling.ai/developers/docs/create-video-generation)

## Wan 3.0 API pricing per second

<!-- prices:start official models=wan-3.0 -->
| Model | Resolution | Official price | loopling | Below official |
| --- | --- | ---: | ---: | ---: |
| Wan 3.0 | 720p | $0.1000 | $0.0770 | 23% |
| Wan 3.0 | 1080p | $0.2000 | $0.1540 | 23% |

US dollars per second of video, audio included. Ours from [`/v1/models`](https://loopling.ai/v1/models), read on January 1, 2027; the official prices from the makers' own pages.
<!-- prices:end -->

A 5-second Wan 3.0 clip costs <!-- prices:start clip5 model=wan-3.0 -->$0.39 at 720p and $0.77 at 1080p<!-- prices:end --> on loopling, a 15-second one <!-- prices:start clip model=wan-3.0 seconds=15 -->$1.16 at 720p and $2.31 at 1080p<!-- prices:end -->.
A first frame, a last frame, a reference image or a reference sound adds nothing.

**With a reference video**, its seconds bill at the same price as the clip's. So a 5-second clip with a 4-second reference bills 9 seconds: <!-- prices:start cost model=wan-3.0 resolution=720p seconds=9 -->$0.70<!-- prices:end --> at 720p.

What a video costs at each length, beside the official price: [Wan 3.0 API pricing](https://loopling.ai/developers/guides/wan-3.0-api-pricing). As tables: [docs/pricing.md](docs/pricing.md).

The live list, no key needed:

```bash
curl https://loopling.ai/v1/models
```

## At a glance

| | Wan 3.0 |
| --- | --- |
| `model` | `wan-3.0` |
| Length | 4–15 s, whole seconds (5 when you leave it out) |
| Resolution | `720p` or `1080p` (`720p` when you leave it out) |
| Frame | 30 fps |
| Aspect ratio | `16:9`, `4:3`, `1:1`, `3:4`, `9:16`, or `adaptive` with a first frame: its shape, or the closest of the five |
| Starts from | Text, a first frame, a first and a last frame, or references |
| References | Up to 20: 10 images, 5 videos and 5 sounds. Frames or references, not both |
| Reference videos | 1–15 s each, 15 s in all, up to 50 MB each |
| Reference sounds | 1–15 s each, 15 s in all, with an image or a video beside them |
| Images | Up to 20 MB each, 300–6,000 px a side |
| Prompt | Always required, up to <!-- prices:start chars model=wan-3.0 -->20,000<!-- prices:end --> characters |
| Sound | On, unless you send `generate_audio: false` |

## What it does not take

Each of these answers `400` before anything is charged, with a sentence that says what to send instead.

- **No 480p and no 4K.** `720p` or `1080p`.
- **No 21:9.** Five fixed ratios: `16:9`, `4:3`, `1:1`, `3:4` and `9:16`.
- **No clip past 15 seconds.** Alibaba renders longer ones; this API stops at 15. Seedance 2.6 runs to 30: [seedance-2.6-api](https://github.com/loopling-ai/seedance-2.6-api).
- **No file and no web page as a reference.** Put what it says in the prompt.
- **No reference sound on its own.** Send an image or a video with it.
- **No frames beside references.** Choose one, or send the frame as one of `reference_image_urls`.
- **No edit, no extend, no draft.** Wan 3.0 makes new clips only here. Seedance 2.6 edits and extends.

Every model's limits: [Models & pricing](https://loopling.ai/developers/docs/models).

## Quickstart

### Wan 3.0 MCP server for Claude Code, Codex and Cursor

Add our MCP server, sign in with your browser, and ask for a clip in the chat, from words or from your own pictures. You need no API key, only one top-up, from $10.

Claude Code: run this in a terminal, then type `/mcp` in Claude Code, pick loopling and sign in.

```bash
claude mcp add --transport http --scope user loopling https://loopling.ai/mcp
```

Codex: run this in a terminal, then sign in on the page it opens.

```bash
codex mcp add loopling --url https://loopling.ai/mcp
```

Cursor, Gemini CLI, Claude's chat, and how to set what each may spend: [video and image generation MCP server](https://github.com/loopling-ai/video-generation-mcp).

### Wan 3.0 from your own code

You need a loopling account with one completed top-up, then a key from [API keys](https://loopling.ai/developers/keys). Set it as `LOOPLING_API_KEY`. Step by step: [Wan 3.0 API access](https://loopling.ai/developers/guides/wan-3.0-api-access).

As pasted, each quickstart makes one 5-second clip at 720p: <!-- prices:start cost model=wan-3.0 resolution=720p seconds=5 -->$0.39<!-- prices:end -->. Send `"resolution": "1080p"` and it costs <!-- prices:start cost model=wan-3.0 resolution=1080p seconds=5 -->$0.77<!-- prices:end -->.

### curl

It submits, prints the id, reads the status every 5 seconds, then saves the MP4. After a 429, a 5xx or a lost connection it reads again. It needs `curl` and `jq`. Stopped it early? The clip is still made: [read it by its id](https://loopling.ai/developers/docs/get-video-generation).

```bash
R=$(curl -sS https://loopling.ai/v1/video/generations \
  -H "Authorization: Bearer $LOOPLING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "wan-3.0",
    "prompt": "A paper boat drifts down a rain-soaked street at dusk, the camera low beside it; rain on stone, a far-off tram bell.",
    "aspect_ratio": "16:9",
    "resolution": "720p",
    "duration": 5
  }')
ID=$(printf '%s' "$R" | jq -r '.id // empty')
echo "${ID:-$R}"

s=${ID:+queued}
while [ "$s" = queued ] || [ "$s" = running ]; do
  sleep 5
  R=$(curl -sS -w '%{http_code}' https://loopling.ai/v1/video/generations/$ID \
    -H "Authorization: Bearer $LOOPLING_API_KEY") || continue
  case "$R" in *429|*5??) continue ;; esac
  s=$(printf '%s' "${R%???}" | jq -r '.error.message // .status')
done
[ -z "$ID" ] || [ "$s" = succeeded ] || echo "Generation $ID ended: ${s:-$R}"

[ "$s" = succeeded ] && curl -fL https://loopling.ai/v1/video/generations/$ID/content \
  -H "Authorization: Bearer $LOOPLING_API_KEY" \
  -o boat.mp4
```

### Python

```python
import os
import time

import requests

API = "https://loopling.ai/v1/video/generations"
HEADERS = {"Authorization": f"Bearer {os.environ['LOOPLING_API_KEY']}"}

# 1. Submit
res = requests.post(
    API,
    headers=HEADERS,
    json={
        "model": "wan-3.0",
        "prompt": "A paper boat drifts down a rain-soaked street at dusk, the camera low beside it; rain on stone, a far-off tram bell.",
        "aspect_ratio": "16:9",
        "resolution": "720p",
        "duration": 5,
    },
)
res.raise_for_status()
generation_id = res.json()["id"]
print("Submitted", generation_id)

# 2. Poll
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

# 3. Download. The link is valid for 7 days.
with open("boat.mp4", "wb") as f:
    f.write(requests.get(gen["video"]["url"]).content)
```

### Node

Node 18 or later. No package to install.

```javascript
import fs from 'node:fs'

const API = 'https://loopling.ai/v1/video/generations'
const key = process.env.LOOPLING_API_KEY
if (!key) throw new Error('Set LOOPLING_API_KEY first.')
const headers = { Authorization: `Bearer ${key}` }

// 1. Submit
const res = await fetch(API, {
  method: 'POST',
  headers: { ...headers, 'Content-Type': 'application/json' },
  body: JSON.stringify({
    model: 'wan-3.0',
    prompt: 'A paper boat drifts down a rain-soaked street at dusk, the camera low beside it; rain on stone, a far-off tram bell.',
    aspect_ratio: '16:9',
    resolution: '720p',
    duration: 5,
  }),
})
const generation = await res.json()
if (!res.ok) throw new Error(generation.error?.message ?? `HTTP ${res.status}`)
console.log('Submitted', generation.id)

// 2. Poll
let gen
for (;;) {
  const poll = await fetch(`${API}/${generation.id}`, { headers })
  if (poll.status >= 429) { // on a 429 or a 5xx, read again
    await new Promise((r) => setTimeout(r, 5000))
    continue
  }
  gen = await poll.json()
  if (!poll.ok) throw new Error(gen.error?.message ?? `HTTP ${poll.status}`)
  if (gen.status === 'succeeded') break
  if (gen.status === 'failed' || gen.status === 'cancelled') throw new Error(gen.error?.message ?? gen.status)
  await new Promise((r) => setTimeout(r, 5000))
}

// 3. Download. The link is valid for 7 days.
const file = await fetch(gen.video.url)
await fs.promises.writeFile('boat.mp4', Buffer.from(await file.arrayBuffer()))
```

### From a first and a last frame, in Python

Both are public `http` or `https` images. The clip opens on the first and closes on the last. Send `first_frame_url` alone to set only the opening. Send `aspect_ratio` too: each frame is cut to that shape, from its centre.

```python
import os

import requests

res = requests.post(
    "https://loopling.ai/v1/video/generations",
    headers={"Authorization": f"Bearer {os.environ['LOOPLING_API_KEY']}"},
    json={
        "model": "wan-3.0",
        "prompt": "The girl lets the kite go and the camera lifts past it, out over the sea, to the hot-air balloon of the last frame",
        "first_frame_url": "https://raw.githubusercontent.com/loopling-ai/kling-4.5-api/main/assets/kling-4.5-red-kite.webp",
        "last_frame_url": "https://raw.githubusercontent.com/loopling-ai/muse-video-2-api/main/assets/muse-video-2-balloon-sea-cliff.webp",
        "aspect_ratio": "16:9",
        "resolution": "720p",
        "duration": 5,
    },
)
res.raise_for_status()
print(res.json()["id"])  # poll it as in the quickstart
```

As pasted, 5 seconds at 720p: <!-- prices:start cost model=wan-3.0 resolution=720p seconds=5 -->$0.39<!-- prices:end -->. The two frames are stills we host; put your own links in their place.

### From images and a video, in Python

Images set who and what, a video sets the motion. Each is a public `http` or `https` URL. Say in the prompt what each one is.

```python
import os

import requests

res = requests.post(
    "https://loopling.ai/v1/video/generations",
    headers={"Authorization": f"Bearer {os.environ['LOOPLING_API_KEY']}"},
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
print(res.json()["id"])  # poll it as in the quickstart
```

As pasted, 4 seconds at 720p with a 4-second reference clip, so 8 seconds: <!-- prices:start cost model=wan-3.0 resolution=720p seconds=8 -->$0.62<!-- prices:end -->. With the two images alone, <!-- prices:start cost model=wan-3.0 resolution=720p seconds=4 -->$0.31<!-- prices:end -->. The images and the clip are files we host; put your own links in their place.

## Examples

The same code as files: [`quickstart.sh`](examples/quickstart.sh), [`quickstart.py`](examples/quickstart.py), [`quickstart.mjs`](examples/quickstart.mjs), [`frames_to_video.py`](examples/frames_to_video.py) and [`references_to_video.py`](examples/references_to_video.py).

## Questions

### What is Wan 3.0?

Wan 3.0 is Alibaba's video model, out since August 24, 2026. On loopling it costs <!-- prices:start line model=wan-3.0 -->$0.0770 a second at 720p and $0.1540 at 1080p<!-- prices:end -->, and turns text, a first frame, a first and a last frame, or up to 20 references into a clip of 4–15 seconds, with sound on or off. Its model id is `wan-3.0`.

### What does the Wan 3.0 API cost per second?

Wan 3.0 costs <!-- prices:start line model=wan-3.0 -->$0.0770 a second at 720p and $0.1540 at 1080p<!-- prices:end --> on loopling, with sound or without, against Alibaba's $0.10 and $0.20. Each clip is billed per delivered second, rounded up to the cent once.

### How much below Alibaba's own price is it?

<!-- prices:start below model=wan-3.0 -->23%<!-- prices:end -->, at both sizes. Alibaba's International list asks $0.10 a second at 720p and $0.20 at 1080p (read January 1, 2027); loopling asks <!-- prices:start line model=wan-3.0 -->$0.0770 a second at 720p and $0.1540 at 1080p<!-- prices:end -->.

### What does a 5-second, 10-second or 15-second Wan 3.0 video cost?

A 5-second clip costs <!-- prices:start clip model=wan-3.0 seconds=5 -->$0.39 at 720p and $0.77 at 1080p<!-- prices:end -->. A 10-second clip costs <!-- prices:start clip model=wan-3.0 seconds=10 -->$0.77 at 720p and $1.54 at 1080p<!-- prices:end -->. A 15-second clip costs <!-- prices:start clip model=wan-3.0 seconds=15 -->$1.16 at 720p and $2.31 at 1080p<!-- prices:end -->.

### What does a reference video cost?

Its seconds bill at the price of the clip's. A 10-second clip with a 10-second reference bills 20 seconds: <!-- prices:start cost model=wan-3.0 resolution=720p seconds=20 -->$1.54<!-- prices:end --> at 720p and <!-- prices:start cost model=wan-3.0 resolution=1080p seconds=20 -->$3.08<!-- prices:end --> at 1080p. Reference images and sounds add nothing.

### What does $10 buy?

About <!-- prices:start buys model=wan-3.0 usd=10 -->129 seconds at 720p or 64 at 1080p<!-- prices:end --> of Wan 3.0. $10 is the smallest top-up.

### How do I get a Wan 3.0 API key?

Sign in at [loopling.ai](https://loopling.ai/developers/keys) with Google or an emailed link, make one top-up, from $10, and create a key. No waitlist and no contract. Then send `"model": "wan-3.0"` to `POST /v1/video/generations`: a second costs <!-- prices:start rate model=wan-3.0 resolution=720p -->$0.0770<!-- prices:end --> at 720p and <!-- prices:start rate model=wan-3.0 resolution=1080p -->$0.1540<!-- prices:end --> at 1080p.

### Wan 3.0 or Seedance 2.5 on the API: what differs?

Per second on loopling, Wan 3.0 costs <!-- prices:start rate model=wan-3.0 resolution=720p -->$0.0770<!-- prices:end --> at 720p and <!-- prices:start rate model=wan-3.0 resolution=1080p -->$0.1540<!-- prices:end --> at 1080p; Seedance 2.5 costs <!-- prices:start rate model=seedance-2.5 resolution=720p -->$0.1745<!-- prices:end --> and <!-- prices:start rate model=seedance-2.5 resolution=1080p -->$0.4150<!-- prices:end -->. Wan 3.0 runs 4–15 seconds and takes up to 20 references. Seedance 2.5 runs 4–30 seconds, renders <!-- prices:start sizes model=seedance-2.5 -->480p, 720p, 1080p and 4K<!-- prices:end -->, takes up to 50 references, and edits and extends a clip. Both are on the same key, with the same request: [seedance-2.5-api](https://github.com/loopling-ai/seedance-2.5-api).

### Is Wan 3.0 open source?

No weights of Wan 3.0 are published: Alibaba's [Wan-AI page on Hugging Face](https://huggingface.co/Wan-AI) has earlier Wan models and none of 3.0 (read January 1, 2027). You call it by API.

### How long can a Wan 3.0 clip be, and at what resolution?

4 to 15 seconds here, in whole seconds, in one request, at <!-- prices:start sizes model=wan-3.0 -->720p and 1080p<!-- prices:end -->, 30 frames a second, in `16:9`, `4:3`, `1:1`, `3:4` or `9:16`, or `adaptive` with a first frame.

### Can Wan 3.0 start from an image, or end on one?

Both. Send `first_frame_url`, and `last_frame_url` beside it to set the ending, with a prompt. A frame adds nothing to the price.

### Can I turn the sound off?

Yes: `"generate_audio": false`. The price is the same.

### Can I call Wan 3.0 from Python?

Yes. Send `POST /v1/video/generations` with `"model": "wan-3.0"` and poll the id it returns: the [Python quickstart](#python) above is the whole script, and the [Python guide](https://loopling.ai/developers/docs/python) has more.

### Can Wan 3.0 edit or extend a clip?

Not on this API: it makes new clips only. Seedance 2.6 does both, on the same key.

### Can I keep my Replicate or fal code with Wan 3.0?

Yes. Change the address and the key. The model keeps its name. [From Replicate](https://github.com/loopling-ai/openai-compatible-video-api/blob/main/docs/replicate-alternative-for-video-generation.md) · [From fal](https://github.com/loopling-ai/openai-compatible-video-api/blob/main/docs/fal-ai-alternative-for-video-generation.md)

### Can I call Wan 3.0 with the OpenAI SDK?

Yes. Set the address, the key and the model:

```python
import os

from openai import OpenAI

client = OpenAI(base_url="https://loopling.ai/v1", api_key=os.environ["LOOPLING_API_KEY"])
video = client.videos.create_and_poll(
    model="wan-3.0",
    prompt="A paper lantern drifting over a night harbour, slow dolly in",
    seconds="8",
    size="1280x720",
)
client.videos.download_content(video.id).write_to_file("lantern.mp4")
```

As pasted: 8 seconds at 720p, <!-- prices:start cost model=wan-3.0 resolution=720p seconds=8 -->$0.62<!-- prices:end -->.

## What you don't pay for

- A failed generation. It reads `failed` with `ink_charged: 0`.
- A deposit or a processing fee.
- Credit that expires. Yours doesn't.

Clips carry no watermark and are kept until you delete them.

## Same key, other models

<!-- prices:start siblings self=wan-3.0 -->
| Model | `model` | From, per second | Length | Code |
| --- | --- | ---: | --- | --- |
| MAGI-2.5 | `magi-2.5` | $0.0770 at 1080p | 4–30 s | [Model page](https://loopling.ai/developers/models/magi-2.5) |
| PixVerse V7 | `pixverse-v7` | $0.0270 at 480p | 4–60 s | [pixverse-v7-api](https://github.com/loopling-ai/pixverse-v7-api) |
| Gemini Omni 1.2 Flash | `omni-1.2-flash` | $0.0535 at 720p | 3–15 s | [Model page](https://loopling.ai/developers/models/omni-1.2-flash) |
| Seedance 2.6 | `seedance-2.6` | $0.1690 at 720p | 4–30 s | [seedance-2.6-api](https://github.com/loopling-ai/seedance-2.6-api) |
| Seedance 2.6 Flash | `seedance-2.6-flash` | $0.0384 at 480p | 4–30 s | [seedance-2.6-api](https://github.com/loopling-ai/seedance-2.6-api) |
| Muse Video 2 | `muse-video-2` | $0.0616 at 720p | 4–30 s | [muse-video-2-api](https://github.com/loopling-ai/muse-video-2-api) |
| Kling 4.5 | `kling-4.5` | $0.0295 at 480p | 3–45 s | [kling-4.5-api](https://github.com/loopling-ai/kling-4.5-api) |
| Kling 4.0 | `kling-4.0` | $0.0905 at 720p | 4–30 s | [kling-4.0-api](https://github.com/loopling-ai/kling-4.0-api) |
| Seedance 2.0 Mini | `seedance-2.0-mini` | $0.0270 at 480p | 4–15 s | [seedance-2.0-api](https://github.com/loopling-ai/seedance-2.0-api) |
| HappyWan | `happywan` | $0.0385 at 480p | 2–45 s | [happywan-api](https://github.com/loopling-ai/happywan-api) |
| MAGI-2 | `magi-2` | $0.0616 at 1080p | 4–30 s | [magi-2-api](https://github.com/loopling-ai/magi-2-api) |
| Seedance 2.5 Flash | `seedance-2.5-flash` | $0.0517 at 480p | 4–30 s | [seedance-2.5-api](https://github.com/loopling-ai/seedance-2.5-api) |
| Seedance 2.5 | `seedance-2.5` | $0.0775 at 480p | 4–30 s | [seedance-2.5-api](https://github.com/loopling-ai/seedance-2.5-api) |
| Seedance 2.0 | `seedance-2.0` | $0.0541 at 480p | 4–15 s | [seedance-2.0-api](https://github.com/loopling-ai/seedance-2.0-api) |
| Seedance 2.0 Fast | `seedance-2.0-fast` | $0.0375 at 480p | 4–15 s | [seedance-2.0-api](https://github.com/loopling-ai/seedance-2.0-api) |

All of them as ComfyUI nodes: [comfyui-loopling-video](https://github.com/loopling-ai/comfyui-loopling-video). The finished film from your script or a brief, on the same key: [loopling 1.1](https://github.com/loopling-ai/ai-film-generator-api). From [`/v1/models`](https://loopling.ai/v1/models), read on January 1, 2027.
<!-- prices:end -->

---

loopling is an independent API provider, not affiliated with the models' makers.
