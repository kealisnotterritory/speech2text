from __future__ import annotations
import sys
from pathlib import Path
from shutil import which
from faster_whisper import WhisperModel

AUDIO_EXTS = {".wav", ".mp3", ".m4a", ".aac", ".flac", ".ogg", ".wma", ".mp4", ".mkv", ".webm"}

def here() -> Path:
    try:
        return Path(__file__).resolve().parent
    except NameError:
        return Path.cwd()

def ffmpeg_available() -> bool:
    exe = "ffmpeg.exe" if sys.platform.startswith("win") else "ffmpeg"
    return which("ffmpeg") is not None or (here() / exe).exists()

def pick_audio_file() -> Path:
    candidates = [p for p in here().iterdir() if p.suffix.lower() in AUDIO_EXTS]
    if len(candidates) == 1:
        return candidates[0]

    try:
        import tkinter as tk
        from tkinter import filedialog
        root = tk.Tk(); root.withdraw()
        path = filedialog.askopenfilename(
            title="Select audio/video file",
            filetypes=[("Audio/Video", "*.wav *.mp3 *.m4a *.aac *.flac *.ogg *.wma *.mp4 *.mkv *.webm"),
                       ("All files", "*.*")]
        )
        if path:
            return Path(path)
    except Exception:
        pass

    print("No audio file found. Put one in this folder or select manually.")
    sys.exit(1)

def to_srt_timestamp(t: float) -> str:
    t = float(t)
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = int(t % 60)
    ms = int(round((t - int(t)) * 1000))
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def main():
    print("Starting transcription...")

    if not ffmpeg_available():
        print("FFmpeg not found. Put ffmpeg.exe next to this script or add it to PATH.")

    audio_path = pick_audio_file()
    if not audio_path.exists():
        print(f"File not found: {audio_path}")
        sys.exit(1)

    print(f"Input file: {audio_path.name}")

    models_dir = here() / "models"
    models_dir.mkdir(exist_ok=True)
    model = WhisperModel(
        "small",
        device="cpu",
        compute_type="int8",
        download_root=str(models_dir),
        local_files_only=False
    )

    segments_gen, info = model.transcribe(
        str(audio_path),
        beam_size=5,
        vad_filter=True,
        word_timestamps=False,
    )

    segments = list(segments_gen)
    print(f"Language: {info.language} (confidence: {info.language_probability:.2f})")

    out_txt = audio_path.with_suffix(".txt")
    out_txt.write_text("\n".join(s.text.strip() for s in segments), encoding="utf-8")
    print(f"Saved TXT: {out_txt}")

    out_srt = audio_path.with_suffix(".srt")
    with out_srt.open("w", encoding="utf-8") as f:
        for i, seg in enumerate(segments, 1):
            f.write(f"{i}\n{to_srt_timestamp(seg.start)} --> {to_srt_timestamp(seg.end)}\n{seg.text.strip()}\n\n")
    print(f"Saved SRT: {out_srt}")

    try:
        if sys.platform.startswith("win"):
            import os
            os.startfile(out_txt)
    except:
        pass

    print("Done.")

if __name__ == "__main__":
    main()
