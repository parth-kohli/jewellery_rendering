import subprocess
import uuid
import json
import os
BLENDER = "blender"
SCRIPT = "blender.py"
BASE = os.path.dirname(os.path.abspath(__file__))
def render(stl, params):
    render_dir = os.path.join(BASE, "data", "renders")
    os.makedirs(render_dir, exist_ok=True)
    output = os.path.join(render_dir, f"{uuid.uuid4()}.png")
    print(output)
    subprocess.run([BLENDER,"--background", "--python", SCRIPT,"--", stl, json.dumps(params), output])
    return output

