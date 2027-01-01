# Wan 3.0 API pricing

loopling sells the Wan 3.0 API pay as you go, with no subscription: <!-- prices:start line model=wan-3.0 -->$0.0770 a second at 720p and $0.1540 at 1080p<!-- prices:end -->, sound on or off at the same price. That is <!-- prices:start below model=wan-3.0 -->23%<!-- prices:end --> below Alibaba's own $0.10 and $0.20 (its International list, read January 1, 2027).

## A clip

<!-- prices:start ladder model=wan-3.0 seconds=4,5,6,8,10,12,15 -->
| Clip | 720p | 1080p |
| --- | ---: | ---: |
| 4 s | $0.31 | $0.62 |
| 5 s | $0.39 | $0.77 |
| 6 s | $0.47 | $0.93 |
| 8 s | $0.62 | $1.24 |
| 10 s | $0.77 | $1.54 |
| 12 s | $0.93 | $1.85 |
| 15 s | $1.16 | $2.31 |

Wan 3.0, audio included. From [`/v1/models`](https://loopling.ai/v1/models), read on January 1, 2027.
<!-- prices:end -->

Text, frames, reference images and sounds all cost this. A failed clip costs nothing.

## Beside the official price

<!-- prices:start official models=wan-3.0 -->
| Model | Resolution | Official price | loopling | Below official |
| --- | --- | ---: | ---: | ---: |
| Wan 3.0 | 720p | $0.1000 | $0.0770 | 23% |
| Wan 3.0 | 1080p | $0.2000 | $0.1540 | 23% |

US dollars per second of video, audio included. Ours from [`/v1/models`](https://loopling.ai/v1/models), read on January 1, 2027; the official prices from the makers' own pages.
<!-- prices:end -->

## With a reference video

A video you send is billed too, at the same price per second: the clip's seconds plus the reference's.

| At 720p on Wan 3.0 | Seconds billed | Price |
| --- | --- | ---: |
| 5 s with a 4 s reference video | 5 + 4 | <!-- prices:start cost model=wan-3.0 resolution=720p seconds=9 -->$0.70<!-- prices:end --> |
| 10 s with a 10 s reference video | 10 + 10 | <!-- prices:start cost model=wan-3.0 resolution=720p seconds=20 -->$1.54<!-- prices:end --> |
| 15 s with a 15 s reference video | 15 + 15 | <!-- prices:start cost model=wan-3.0 resolution=720p seconds=30 -->$2.31<!-- prices:end --> |

## What a budget buys

<!-- prices:start money models=wan-3.0 usd=100 -->
| Model | 720p | 1080p |
| --- | ---: | ---: |
| Wan 3.0 | 1,298 s | 649 s |

Whole seconds of video $100 buys. From [`/v1/models`](https://loopling.ai/v1/models), read on January 1, 2027.
<!-- prices:end -->

## Read the price in code

```python
import math

import requests

model = requests.get("https://loopling.ai/v1/models/wan-3.0").json()
for resolution, rate in model["pricing"]["usd_payg_per_second"].items():
    clip = math.ceil(round(rate * 15 * 100, 6)) / 100  # rounded up to the cent, once a clip
    print(resolution, f"${rate} a second", f"${clip:.2f} for 15 seconds")
```

No key needed. When a clip is charged, and how the rounding goes: [Pricing, for every model](https://github.com/loopling-ai/seedance-api/blob/main/docs/pricing.md#when-you-are-charged).
