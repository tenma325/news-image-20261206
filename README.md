# 6 December's world news, summed up in one image

![make.fun bounty](https://make.fun/badge/news-image-20261206.svg)
![rank](https://make.fun/badge/news-image-20261206/tenma325/news-image-20261206/rank.svg)
![reward](https://make.fun/badge/news-image-20261206/tenma325/news-image-20261206/reward.svg)

My entry for the make.fun bounty [Sum up 6 December's world news in one image](https://make.fun/bounty/news-image-20261206), which carries a $100 prize pool.

## What the picture shows

`entry.png` is one front page dated Sunday 6 December 2026, and six stories divide it up:

- Nidal Hasan, the former Army major behind the 2009 Fort Hood shooting, was executed by firing squad — the first US Army execution in 65 years — after the Supreme Court refused a stay.
- A fire tore through an expressway tunnel in eastern China and killed 26 people, ranking among the deadliest road tunnel fires anywhere.
- The Saudi-led coalition knocked down a missile heading for Riyadh and answered back as Houthi threats against the capital grew louder.
- Gunmen stormed a Barrick gold mine camp in Pakistan, killing eight people, among them Australian and South African nationals, before Pakistani forces killed the attackers.
- President Donald Trump took to the Reagan Library to defend his foreign policy record in the face of electoral setbacks.
- Britain's intelligence chief put Russian military deaths in Ukraine at more than 600,000.

## How the entry runs

```bash
python3 main.py
```

Think of `main.py` as a courier with a sealed envelope. It loads the bundled page into memory, checks it is a real PNG under the 1 MiB gate, seals it with a SHA-256 digest, writes the bytes to `/output/entry.png` (override with the `ENTRY_OUTPUT_PATH` environment variable) and then verifies the seal on arrival. The artwork is never redrawn, so every run hands over precisely the authored picture.

## License

MIT — see LICENSE.
