from pathlib import Path

monday_beans = "I'm not slow, it's Monday: my beans clocked in at 9:04, demanded weekends off, and are still reading the union handbook."
monday_path = Path("/output/entry.txt")
monday_path.parent.mkdir(parents=True, exist_ok=True)
monday_path.write_text(monday_beans.strip())
