import unittest

from reel_hooks import CATEGORIES, generate


class GenerateTest(unittest.TestCase):
    def test_all_categories_produce_output(self):
        for category in CATEGORIES:
            result = generate(category, "ente topic", seed=1)
            self.assertTrue(result["hooks"], category)
            self.assertTrue(result["caption"], category)
            self.assertTrue(result["hashtags"], category)
            self.assertTrue(result["pinned_comment"], category)

    def test_deterministic_seed(self):
        a = generate("story", "bus stop", seed=42)
        b = generate("story", "bus stop", seed=42)
        self.assertEqual(a, b)

    def test_different_seeds_can_differ(self):
        results = {tuple(generate("comedy", "kalyanam", seed=s)["hooks"]) for s in range(10)}
        self.assertGreater(len(results), 1)

    def test_topic_is_inserted(self):
        result = generate("tech", "AI video", seed=3)
        self.assertTrue(any("AI video" in h for h in result["hooks"]))

    def test_default_topic_when_empty(self):
        result = generate("money", "", seed=3)
        self.assertTrue(result["topic"])
        self.assertTrue(all("{topic}" not in h for h in result["hooks"]))

    def test_no_placeholder_left_anywhere(self):
        for category in CATEGORIES:
            result = generate(category, "x", seed=5)
            self.assertNotIn("{topic}", result["caption"])
            for hook in result["hooks"]:
                self.assertNotIn("{topic}", hook)

    def test_hook_count_respected(self):
        self.assertEqual(len(generate("job", "Europe job", seed=1, hook_count=3)["hooks"]), 3)
        self.assertEqual(len(generate("job", "Europe job", seed=1, hook_count=99)["hooks"]),
                         len(CATEGORIES["job"]["hooks"]))

    def test_unknown_category_raises(self):
        with self.assertRaises(ValueError):
            generate("dance", "x")

    def test_hashtags_start_with_hash(self):
        for category in CATEGORIES:
            for tag in generate(category, "x", seed=2)["hashtags"]:
                self.assertTrue(tag.startswith("#"), tag)


if __name__ == "__main__":
    unittest.main()
