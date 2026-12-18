# 🎬 Malayalam Reel Hook Generator

**Free Malayalam / Manglish Instagram Reel hook + caption generator — no signup, works offline.**

Malayalam creators-inu vendi: category select cheyyu, topic type cheyyu, scroll-stopping **hook**, **caption**, **hashtags**, **pinned comment** — ellaam oru click-il.

## ✨ Live demo

**https://adwinshju-netizen.github.io/malayalam-reel-hook-generator/**

Phone-il open cheythu, topic type cheythu, Copy button tap cheyyu. Athra mathi.

## Categories

| Category | Use |
|---|---|
| 😂 Comedy | chirippikkunna reels |
| 👀 Story / Cliffhanger | kadha series, Part 2 tease |
| 🤖 Tech / AI | tips, free tools |
| 💰 Money | saving, finance tips |
| 💼 Job / Career | job updates, interview |
| 🔥 Motivation | daily motivation |

## Example

Topic: `bus stop-ile aparichithan`, Category: Story

```text
HOOKS (first 3 seconds-il parayuka):
1. bus stop-ile aparichithan — avasanam sambhavichathu aarum pratheekshichilla
2. Aa rathri bus stop-ile aparichithan kandappol ente kai virachu…
...

CAPTION:
bus stop-ile aparichithan — Part 2 venamenkil follow cheyyu, nale varum 👀

PINNED COMMENT:
Part 2-il enthu sambhavikkum ennu guess cheyyu 👇
```

## 🐍 Python CLI

No dependencies — Python 3.10+ standard library only.

```bash
git clone https://github.com/adwinshju-netizen/malayalam-reel-hook-generator.git
cd malayalam-reel-hook-generator

python3 -m reel_hooks --category story --topic "bus stop-ile aparichithan" --seed 7
python3 -m reel_hooks --category tech --topic "AI video" --json
```

Same `--seed` = same result, every time.

As a library:

```python
from reel_hooks import generate

result = generate("comedy", "ente friend-inte kalyanam", seed=1)
print(result["hooks"][0])
print(result["caption"], " ".join(result["hashtags"]))
```

## 🌐 Demo page (offline)

`index.html` is a single self-contained file — download it, open it in any
browser, it works with no internet. Regenerate it after editing templates:

```bash
python3 build_demo.py
```

## 🧪 Tests

```bash
python3 -m unittest discover -s tests -v
```

## 🤝 Contribute

Puthiya hook templates add cheyyanamenkil `reel_hooks/data.py`-il category
select cheythu original template add cheyyu, `python3 build_demo.py` run
cheyyu, pull request ayakkuka. Copied hooks from other creators venda —
original mathram.

## Licence

MIT — free aayi use cheyyaam, share cheyyaam. Creator friends-inu share cheyyu 🤝
