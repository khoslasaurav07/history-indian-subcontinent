import runpy
from pathlib import Path


builder = runpy.run_path(str(Path(__file__).with_name("build-guide-v1.py")))
render = builder["main"]
render.__globals__.update(TAKE_VERSION=2, LENGTH_SCALE=1.32, HEAD_LEAD=0.7)
gaps = (0.82, 1.12, 0.81, 0.91, 0.67, 1.18)
render.__globals__["SENTENCES"] = [
    (*sentence[:-1], gap) for sentence, gap in zip(builder["SENTENCES"], gaps, strict=True)
]
render()
