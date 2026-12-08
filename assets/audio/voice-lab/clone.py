"""Local Qwen3-TTS reference-voice test. Does not upload reference audio."""
import argparse
import json
from pathlib import Path
import time

parser = argparse.ArgumentParser()
parser.add_argument('--model', default='mlx-community/Qwen3-TTS-12Hz-0.6B-Base-bf16')
parser.add_argument('--reference', required=True, type=Path)
parser.add_argument('--transcript', required=True, type=Path, help='UTF-8 exact reference transcript')
parser.add_argument('--text', required=True, help='New sentence to synthesize')
parser.add_argument('--output', required=True, type=Path)
args = parser.parse_args()
if not args.reference.is_file():
    parser.error('Reference audio does not exist')
ref_text = args.transcript.read_text(encoding='utf-8').strip()
if not ref_text or not args.text.strip():
    parser.error('Transcript and target text must not be empty')
if args.output.exists():
    parser.error('Output exists; choose a new filename')

import mlx.core as mx
import numpy as np
import soundfile as sf
from huggingface_hub import snapshot_download
from mlx_audio.tts.utils import load_model

model_id = args.model
model_path = snapshot_download(model_id, local_files_only=True)
model = load_model(model_path)
mx.random.seed(42)
start = time.monotonic()
results = list(model.generate(text=args.text, ref_audio=str(args.reference.resolve()),
                              ref_text=ref_text, lang_code='chinese', max_tokens=600))
if not results:
    raise RuntimeError('Model returned no audio')
audio = np.concatenate([np.asarray(r.audio).reshape(-1) for r in results])
if not audio.size or not np.isfinite(audio).all():
    raise RuntimeError('Invalid generated audio')
args.output.parent.mkdir(parents=True, exist_ok=True)
sf.write(args.output, audio, results[0].sample_rate, subtype='PCM_16')
record = dict(model=model_id, snapshot=Path(model_path).name,
              reference=str(args.reference.resolve()), reference_text=ref_text,
              text=args.text, sample_rate=results[0].sample_rate,
              duration_seconds=len(audio)/results[0].sample_rate,
              elapsed_seconds=time.monotonic()-start, seed=42,
              status='generated; human listening review pending')
args.output.with_suffix('.json').write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps(record, ensure_ascii=False, indent=2))
