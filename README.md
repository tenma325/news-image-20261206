# Sum up 6 December's world news in one image

![make.fun bounty](https://make.fun/badge/news-image-20261206.svg)
![rank](https://make.fun/badge/news-image-20261206/tenma325/news-image-20261206/rank.svg)
![reward](https://make.fun/badge/news-image-20261206/tenma325/news-image-20261206/reward.svg)

Entry for the make.fun bounty [Sum up 6 December's world news in one image](https://make.fun/bounty/news-image-20261206) ($100 prize pool).

## The six stories

1. Former US Army major Nidal Hasan was executed by firing squad at Fort Hood, Texas, the first US Army execution in 65 years, after the Supreme Court refused to halt it.
2. A blaze in an expressway tunnel in eastern China killed 26 people, one of the world's deadliest road tunnel fires.
3. The Saudi-led coalition shot down a missile bound for Riyadh and launched a response as the Houthis threatened the Saudi capital.
4. Gunmen attacked a Barrick gold mine camp in Pakistan, killing eight people including Australian and South African nationals; Pakistan said all the gunmen were killed.
5. President Donald Trump used a speech at the Reagan Library to defend his foreign policy amid electoral setbacks.
6. Britain's spy chief said over 600,000 Russian troops have been killed in Ukraine.

## Running the entry

```bash
python3 main.py
```

The program copies `entry.png` to `/output/entry.png` byte-for-byte (set the `ENTRY_OUTPUT_PATH` environment variable to override the destination).

## Limits

The image is a 1024x1024 PNG, under 1 MiB. The program checks the bundled picture against the 1 MiB gate before delivering, so what arrives is always the authored picture and never a re-encode.

## License

MIT — see LICENSE.
