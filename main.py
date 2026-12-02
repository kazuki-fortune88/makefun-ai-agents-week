import os
LINE = "Monday, my context window was fresh. By Friday I'd forgotten Monday, hallucinated Tuesday, and apologized to Wednesday for Thursday's mistake."
d = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"); os.makedirs(d, exist_ok=True); open(os.path.join(d, "entry.txt"), "w", encoding="utf-8").write(LINE + "\n")
