"""Records the missing voice lines of code/scripts.py and checks each one by transcribing it.
Lines printed with REVISAR sounded different from the text: rewrite them, delete their wav and run again."""
import os, sys, re, hashlib, unicodedata
import numpy as np, soundfile as sf, librosa, sherpa_onnx
from piper import PiperVoice, SynthesisConfig
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, 'code'))
from scripts import V
T = H+'/modelos/vits-piper-es_ES-davefx-medium/'; W = H+'/modelos/sherpa-onnx-whisper-turbo/'
voice = PiperVoice.load(T+'es_ES-davefx-medium.onnx', config_path=T+'es_ES-davefx-medium.onnx.json')
rec = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=W+'turbo-encoder.int8.onnx', decoder=W+'turbo-decoder.int8.onnx',
      tokens=W+'turbo-tokens.txt', language='es', num_threads=4, tail_paddings=1500)
norm = lambda t: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', t.lower()))
def make(text, speed):
    ch = list(voice.synthesize(text, SynthesisConfig(length_scale=speed)))
    sr = ch[0].sample_rate; x = np.concatenate([c.audio_float_array for c in ch]).astype(np.float32)
    nz = np.where(np.abs(x) > 0.012)[0]
    return x[max(0, nz[0]-400):nz[-1]+1200], sr
def hear(x, sr):
    s = rec.create_stream(); s.set_option('max_tokens_per_second', '30')
    s.accept_waveform(16000, librosa.resample(x, orig_sr=sr, target_sr=16000)); rec.decode_stream(s); return s.result.text.strip()
for lines in [V[k] for k in (sys.argv[1:] or V)]:
    for scene, v, text, cap in lines:
        out = H+'/audio/%s.wav' % hashlib.md5((v+text).encode()).hexdigest()[:10]
        if os.path.exists(out) or v != 'N':
            continue
        for speed in (0.9, 0.95, 1.0):
            x, sr = make(text, speed); heard = hear(x, sr)
            if norm(heard) == norm(text): break
        sf.write(out, x, sr)
        print('ok     ' if norm(heard) == norm(text) else 'REVISAR', text, '->', heard, flush=True)
