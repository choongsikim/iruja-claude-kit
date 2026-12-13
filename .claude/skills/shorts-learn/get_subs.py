"""유튜브(쇼츠 포함) 링크에서 자막을 내려받아 읽기 쉬운 글로 바꾼다.

사용법:
    python get_subs.py <유튜브 링크> [저장 폴더]

결과:
    저장 폴더(기본: shorts_notes)에 <영상ID>.txt 저장
    첫 줄: 제목 | 채널 | 링크, 그 아래: 자막 본문
    자막이 없으면 "자막 없음"을 알리고 종료 코드 2로 끝낸다.

필요한 것:
    yt-dlp  (설치: pip install -U yt-dlp  또는  winget install yt-dlp)
"""
import glob
import os
import re
import shutil
import subprocess
import sys

LANGS = "ko.*,ko,en.*,en"  # 한국어 먼저, 없으면 영어


def vtt_to_text(vtt: str) -> str:
    """VTT 자막에서 시간표·태그를 빼고, 자동자막의 겹치는 줄을 지운다."""
    lines = []
    for line in vtt.splitlines():
        line = line.strip()
        if not line or line == "WEBVTT" or "-->" in line:
            continue
        if line.startswith(("Kind:", "Language:", "NOTE")) or line.isdigit():
            continue
        line = re.sub(r"<[^>]+>", "", line).strip()  # <00:00:01.000><c> 같은 태그 제거
        if line and (not lines or lines[-1] != line):
            lines.append(line)
    return "\n".join(lines)


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def main():
    if len(sys.argv) < 2:
        print("사용법: python get_subs.py <유튜브 링크> [저장 폴더]")
        sys.exit(1)
    url = sys.argv[1]
    out_dir = sys.argv[2] if len(sys.argv) > 2 else "shorts_notes"
    os.makedirs(out_dir, exist_ok=True)

    ytdlp = shutil.which("yt-dlp")
    if not ytdlp:
        print("yt-dlp가 없습니다. 먼저 설치: pip install -U yt-dlp")
        sys.exit(1)

    info = run([ytdlp, "--skip-download", "--print", "%(id)s|%(title)s|%(channel)s", url])
    if info.returncode != 0:
        print("영상 정보를 못 읽었습니다:\n" + info.stderr[-500:])
        sys.exit(1)
    vid, title, channel = (info.stdout.strip().splitlines()[-1].split("|") + ["", ""])[:3]

    tmp = os.path.join(out_dir, "_tmp_" + vid)
    run([ytdlp, "--skip-download", "--write-subs", "--write-auto-subs",
         "--sub-langs", LANGS, "--sub-format", "vtt", "-o", tmp, url])

    files = sorted(glob.glob(tmp + "*.vtt"), key=lambda f: (".ko" not in f, f))
    if not files:
        print(f"자막 없음: {title} ({url}) — 캡처나 내용 요약을 받아야 합니다.")
        sys.exit(2)

    with open(files[0], encoding="utf-8") as f:
        text = vtt_to_text(f.read())
    for f in files:
        os.remove(f)

    out_path = os.path.join(out_dir, f"{vid}.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(f"{title} | {channel} | {url}\n\n{text}\n")
    print(out_path)


if __name__ == "__main__":
    main()
