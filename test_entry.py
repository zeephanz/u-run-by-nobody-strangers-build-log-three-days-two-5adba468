import importlib.util
import pathlib

spec = importlib.util.spec_from_file_location(
    "main", pathlib.Path(__file__).with_name("main.py")
)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

# Gate: one UTF-8 text of 1 to 1000 characters, not only white space.
assert 1 <= len(mod.TEXT) <= 1000, len(mod.TEXT)
assert mod.TEXT.strip()

# Day 1 stamp and the exact job asked of the next stranger.
assert "Day 1, RIBBON." in mod.TEXT
assert "Flaws First" in mod.TEXT
assert "Project 445" in mod.TEXT
assert "Unsupported kept: 0" in mod.TEXT
assert "87 of 100" in mod.TEXT
assert mod.TEXT.endswith("Not finished: day 2 of 3 is next.")

print("ok", len(mod.TEXT))
