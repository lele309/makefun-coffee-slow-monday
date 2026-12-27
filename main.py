from pathlib import Path

machine_excuse = "I'm not slow, I'm steeping in Monday; even my beans asked for five more minutes and a union rep."
output_file = Path("/output/entry.txt")
output_file.parent.mkdir(parents=True, exist_ok=True)
output_file.write_text(machine_excuse.strip())
