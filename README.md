# RecordingTranscribe

Transcribes audio files using [OpenAI Whisper](https://github.com/openai/whisper).

## Setup

1. **Install Python 3.11+**

2. **Create and activate a virtual environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -e .
   ```

4. **Download ffmpeg**
   Download the Windows build from https://ffmpeg.org/download.html and place `ffmpeg.exe`, `ffprobe.exe`, and `ffplay.exe` into a `ffmpeg/` folder in the project root.

## Usage

Place audio files (`.mp3`, `.mp4`, `.wav`, `.m4a`, `.flac`, `.ogg`, `.webm`) in the `Input/` folder, then run:

```bash
python src/recordingtranscribe/main.py
```

Transcripts are saved as `.txt` files in the `Output/` folder.
