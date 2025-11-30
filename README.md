# Ses2Metin — Offline Whisper Speech-to-Text Tool

Ses2Metin is a simple and lightweight offline speech-to-text (STT) tool built using
the `faster-whisper` library. The Whisper model is downloaded once into the local
`./models` directory and works fully offline afterward. Supports both audio and video
formats, and generates clean `.txt` and `.srt` subtitle outputs.

---

##  Features

- Single-file execution (`stt.py`)
- Fully offline after the first run
- Audio + video file support (`.wav`, `.mp3`, `.m4a`, `.mp4`, `.mkv`, etc.)
- Automatic language detection
- Outputs both `.txt` and `.srt` subtitle files
- Auto-selects the only audio file in the folder
- Automatically opens output `.txt` file on Windows
- Powered by faster-whisper (fast + optimized)

---

##  Installation

Install dependencies:

pip install -r requirements.txt

### FFmpeg Requirement

You need FFmpeg installed.

Either:

- Add ffmpeg to your PATH  
OR
- Place ffmpeg.exe next to stt.py

---

##  Usage

Run the script:

python stt.py

### Behavior

- If the folder contains exactly one audio/video file → automatic transcription  
- Otherwise → a file selection dialog will open

### Output files

- input.wav → input.txt  
- input.wav → input.srt

Both files are saved in the same directory as the input file.

---

##  Model Information

Default model:

small

Downloaded into:

./models/

Do not upload the models directory to GitHub.

---

##  Project Structure

ses2metin/
│
├── stt.py
├── README.md
├── requirements.txt
└── .gitignore

---

## License

MIT License.

