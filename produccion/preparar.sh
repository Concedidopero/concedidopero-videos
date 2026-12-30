#!/bin/bash
# Installs what is needed to build videos on a clean Linux machine (needs ffmpeg).
set -e
cd "$(dirname "$0")"
pip install -q pycairo numpy soundfile librosa sherpa-onnx piper-tts fonttools
mkdir -p modelos fuente ~/.fonts
B=https://github.com/k2-fsa/sherpa-onnx/releases/download
[ -d modelos/vits-piper-es_ES-davefx-medium ] || curl -sSfL $B/tts-models/vits-piper-es_ES-davefx-medium.tar.bz2 | tar xj -C modelos
[ -d modelos/sherpa-onnx-whisper-turbo ] || curl -sSfL $B/asr-models/sherpa-onnx-whisper-turbo.tar.bz2 | tar xj -C modelos
G=https://raw.githubusercontent.com/google/fonts/main/ofl/fredoka
[ -f fuente/Fredoka.ttf ] || curl -sSfL "$G/Fredoka%5Bwdth%2Cwght%5D.ttf" -o fuente/Fredoka.ttf
python3 - <<'PY'
import os
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
f=instancer.instantiateVariableFont(TTFont('fuente/Fredoka.ttf'),{'wght':700,'wdth':100})
for r in f['name'].names:
    if r.nameID in (1,16,4,6): r.string='FredokaHeavy'
    if r.nameID in (2,17): r.string='Regular'
f.save(os.path.expanduser('~/.fonts/FredokaHeavy.ttf'))
PY
fc-cache -f
echo listo
