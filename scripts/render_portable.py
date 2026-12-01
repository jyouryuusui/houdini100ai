"""Render the accepted still frame from the extracted Houdini Indie project.

Run with Houdini 22.0.466's hython: hython render.py
The project directory is always the parent of this script; no machine-specific paths.
"""
import json, subprocess, sys
from pathlib import Path
import hou
ROOT=Path(__file__).resolve().parent
meta=json.loads((ROOT/'project.json').read_text(encoding='utf8'))
hip=ROOT/meta['hip']; frame=meta['frame']
hou.hipFile.load(str(hip),suppress_save_prompt=True,ignore_load_warnings=True)
hou.setFrame(frame)
hou.putenv('JOB',ROOT.as_posix())
out=ROOT/'render';out.mkdir(exist_ok=True)
exr=out/f'{meta["id"]}_{frame:04}.exr'
usd=out/f'{meta["id"]}_{frame:04}.usdc'
if exr.exists() or usd.exists():
    sys.exit("Render output already exists. Move or rename it before rerendering.")
node=hou.node('/stage/KARMA_XPU_ART_DIRECTED')
if node is None:
    sys.exit("Karma render settings node not found.")
if meta.get('method')=='separate_layers':
    rop=hou.node('/out/USD_LAYER_RENDER')
    layers=out/'layers';layers.mkdir(exist_ok=True)
    for name,value in {'outputimage':exr.as_posix(),'lopoutput':usd.as_posix(),'savetodirectory_directory':layers.as_posix()}.items():
        rop.parm(name).set(value)
    rop.render(frame_range=(frame,frame,1),verbose=True,output_progress=True)
else:
    stage=node.stage()
    if node.errors():
        sys.exit(str(node.errors()))
    if not stage.Flatten().Export(str(usd)):
        sys.exit("USD export failed")
    executable=Path(hou.getenv('HFS'))/'bin'/('husk.exe' if sys.platform=='win32' else 'husk')
    subprocess.run([str(executable),'-f',str(frame),'-n','1','-o',str(exr),str(usd)],check=True)
if not exr.exists():
    sys.exit("Render did not produce an EXR.")
print(f"Rendered: {exr}")
