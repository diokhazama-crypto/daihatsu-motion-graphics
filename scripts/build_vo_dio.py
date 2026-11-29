"""Video "Dio Daihatsu Voice Over": footage + voice over jadi (assets/vo_dio/source.mp4),
ditambah karakter presenter (lip-sync ke voice over), teks per kata, reaksi & CTA.
Memakai mesin build_ayla.py dengan konfigurasi sendiri.

Gaya "Dio roasting" (lihat .claude/skills/dio-roasting/SKILL.md):
  1. python3 scripts/dio_prepare.py <video.mp4>   (footage, suara, transkrip per kata bernomor)
  2. isi REACTS / HL / CARD / CTA di bawah sesuai nomor kata
  3. python3 scripts/build_vo_dio.py  ->  npx remotion render DioVO out/dio_vo.mp4 --crf=23
"""
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_ayla as ba  # noqa: E402

ba.VOICE = os.path.join(ba.ROOT, "assets", "vo_dio", "voice.wav")
ba.WORDS = os.path.join(ba.ROOT, "scripts", "vo_dio_words.json")
ba.OUTDIR = os.path.join(ba.ROOT, "public", "vo_dio")
ba.OUT_JSON = "vo_dio.json"
ba.AUDIO_REL = "vo_dio/audio.wav"
ba.LEAD = 0.0  # footage sudah sinkron dengan suara
ba.TAIL = 0.0
ba.CHARACTER = "sprite"
ba.CAP_Y = 930  # di bawah teks bawaan footage (judul mobil di atas)
# indeks kata: 9-10 "banyak banget." | 26 "gagah."
ba.REACTS = [
    (9, 10, 1, "BANYAK BANGET!"),
    (26, 26, 4, "GAGAH!"),
]
ba.HL = {"daihatsu", "banyak", "sigra", "ayla", "terios", "praktis", "gagah", "promo", "cicilannya", "dio", "grogot",
         "keluarga", "harian"}
_dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                            os.path.join(ba.ROOT, "assets", "vo_dio", "source.mp4")], capture_output=True, text=True).stdout)
ba.SHOTS = [(0, "vo_dio", 0.0, _dur, "FOOTAGE")]  # footage asli utuh, tidak dipotong
ba.CARD = {"user": "@calon_pembeli", "text": "Kak, mobil baru buat keluarga yang bagus apa ya?", "until_word": 5}
ba.CTA = {"name": "DIO DAIHATSU", "phone": "0822-5699-6949", "promo": "PROMO & CICILAN RINGAN",
          "handle": "@dio.daihatsu", "fine": "*Syarat & ketentuan berlaku", "comment": None,
          "start_word": 27, "comment_word": 33}

if __name__ == "__main__":
    ba.build()
