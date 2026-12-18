"""Generator logic: seeded shuffle over original templates."""

import random

from .data import CATEGORIES, DEFAULT_TOPICS

__all__ = ["CATEGORIES", "generate"]


def _fill(template, topic):
    return template.replace("{topic}", topic)


def generate(category="story", topic=None, seed=None, hook_count=5):
    """Return hooks, caption, hashtags and a pinned comment.

    Deterministic for a given seed. Raises ValueError for unknown category.
    """
    if category not in CATEGORIES:
        raise ValueError(
            "unknown category %r (choose from: %s)"
            % (category, ", ".join(sorted(CATEGORIES)))
        )
    topic = (topic or "").strip() or DEFAULT_TOPICS[category]
    rng = random.Random(seed)
    data = CATEGORIES[category]

    hooks = [_fill(t, topic) for t in data["hooks"]]
    rng.shuffle(hooks)
    hooks = hooks[: max(1, min(hook_count, len(hooks)))]

    caption = _fill(rng.choice(data["captions"]), topic)
    hashtags = list(data["hashtags"])
    rng.shuffle(hashtags)
    pinned = rng.choice(data["pinned"])

    return {
        "category": category,
        "topic": topic,
        "hooks": hooks,
        "caption": caption,
        "hashtags": hashtags,
        "pinned_comment": pinned,
    }
