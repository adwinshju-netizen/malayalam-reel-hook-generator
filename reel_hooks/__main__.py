"""CLI: python -m reel_hooks --category story --topic "bus stop" --seed 7"""

import argparse
import json

from .core import CATEGORIES, generate


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="reel_hooks",
        description="Malayalam/Manglish Reel hook + caption generator",
    )
    parser.add_argument("--category", default="story", choices=sorted(CATEGORIES))
    parser.add_argument("--topic", default=None, help="your topic, e.g. 'bus stop-ile aparichithan'")
    parser.add_argument("--seed", type=int, default=None, help="same seed = same result")
    parser.add_argument("--hooks", type=int, default=5, help="how many hooks (default 5)")
    parser.add_argument("--json", action="store_true", help="print JSON instead of text")
    args = parser.parse_args(argv)

    result = generate(args.category, args.topic, seed=args.seed, hook_count=args.hooks)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0

    print("HOOKS (first 3 seconds-il parayuka):")
    for i, hook in enumerate(result["hooks"], 1):
        print(f"{i}. {hook}")
    print("\nCAPTION:")
    print(result["caption"])
    print("\nHASHTAGS:")
    print(" ".join(result["hashtags"]))
    print("\nPINNED COMMENT:")
    print(result["pinned_comment"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
