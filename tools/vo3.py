import sys
args = sys.argv[1:]; sys.argv = sys.argv[:1]
sys.path[:0] = ["/home/claude/vo", "/home/claude/build"]
import voiceover_k as vk
import frames3, glob, importlib, os
for _f in sorted(glob.glob('/home/claude/build/frames_*.py')): importlib.import_module(os.path.basename(_f)[:-3])
for n in args:
    c = frames3.VIDEOS[n]
    vk.VIDEOS[n] = dict(dir=f"/home/claude/build/out_{n}", final=c["final"], segs=c["vo"])
    vk.run(n)
