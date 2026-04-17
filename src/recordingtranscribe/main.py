import os
import sys
from pathlib import Path

import whisper

# Add bundled ffmpeg to PATH so whisper can find it
_ffmpeg_dir = str(Path(__file__).resolve().parents[2] / "ffmpeg")
os.environ["PATH"] = _ffmpeg_dir + os.pathsep + os.environ["PATH"]

AUDIO_EXTENSIONS = {".mp3", ".mp4", ".wav", ".m4a", ".flac", ".ogg", ".webm"}


def transcribe_folder(input_dir: Path, output_dir: Path, model_name: str = "base") -> None:
    audio_files = [f for f in input_dir.iterdir() if f.suffix.lower() in AUDIO_EXTENSIONS]

    if not audio_files:
        print(f"No audio files found in {input_dir}")
        return

    output_dir.mkdir(parents=True, exist_ok=True)
    model = whisper.load_model(model_name)

    for audio_file in audio_files:
        def safe_print(msg: str) -> None:
            print(msg.encode(sys.stdout.encoding, errors="replace").decode(sys.stdout.encoding))

        safe_print(f"Transcribing {audio_file.name} ...")
        result = model.transcribe(str(audio_file))
        out_path = output_dir / (audio_file.stem + ".txt")
        out_path.write_text(result["text"].strip(), encoding="utf-8")
        safe_print(f"  -> saved to {out_path}")


def main() -> None:
    root = Path(__file__).resolve().parents[2]  # project root
    input_dir = root / "Input"
    output_dir = root / "Output"

    if not input_dir.exists():
        print(f"Input folder not found: {input_dir}")
        sys.exit(1)

    transcribe_folder(input_dir, output_dir)


if __name__ == "__main__":
    main()
