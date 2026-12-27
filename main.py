from pathlib import Path

snooze_beans = "I'm not slow — it's Monday, and even my beans hit snooze, called in sick, then asked for a smaller cup."
snooze_path = Path("/output/entry.txt")
snooze_path.parent.mkdir(parents=True, exist_ok=True)
snooze_path.write_text(snooze_beans.strip())
