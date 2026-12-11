#!/bin/bash
# Prépare l'atelier vidéo dans une session neuve.
set -e
T="$(cd "$(dirname "$0")" && pwd)"
mkdir -p /home/claude/build /home/claude/vo /home/claude/kokoro_onnx
cp "$T"/frames.py "$T"/frames3.py "$T"/frames_*.py "$T"/make3.py /home/claude/build/
cp "$T"/voiceover_k.py "$T"/vo3.py /home/claude/vo/
pip install -q --break-system-packages kokoro-onnx soundfile pillow numpy >/dev/null 2>&1 || pip install -q kokoro-onnx soundfile pillow numpy
cd /home/claude/kokoro_onnx
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -s "$f" ] || curl -sSL -o "$f" "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f"
done
ls -la /home/claude/kokoro_onnx
fc-list | grep -qi montserrat && echo "Montserrat OK" || echo "ATTENTION: police Montserrat absente"
