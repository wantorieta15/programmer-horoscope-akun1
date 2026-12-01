"""Funniest One-Line Programmer Horoscope -- Make Fun entry (Akun 1).

Reviser rewrite (struktur berbeda dari builder): baris entri dirakit
dari fragmen bernama oleh assemble_entry(), diperiksa panjang dan
sha256 oleh validate_entry(), lalu ditulis oleh write_entry() ke
direktori hasil resolve_output_dir(). Pure standard library; tanpa
akses jaringan, tanpa kredensial, tanpa membaca file luar repo.
"""

import hashlib
import os

EXPECTED_SHA256 = "756d6f3516726dc1f2b9cd285e52b445eeb2a003f94370b8eff3506b8e40b75f"
MAX_LENGTH = 159

SIGN = "Taurus:"
BLESSING = "the stars bless your Friday 4:59 p.m. deploy"
DASH = "\u2014"
OUTCOME = "production stays up, but your evening plans file a bug report."


def assemble_entry():
    """Rakit baris entri dari fragmen bernama, dipisah satu spasi."""
    parts = [SIGN, BLESSING, DASH, OUTCOME]
    return " ".join(parts)


def validate_entry(text):
    """Pastikan teks 1-159 karakter dan sha256-nya sama dengan yang ditargetkan."""
    if not 1 <= len(text) <= MAX_LENGTH:
        raise ValueError("panjang entri %d di luar gate 1-%d" % (len(text), MAX_LENGTH))
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError("sha256 entri tidak cocok: %s" % digest)
    return text


def resolve_output_dir():
    """Direktori output: MAKEFUN_OUTPUT_DIR atau fallback /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(text, out_dir):
    """Tulis teks langsung ke entry.txt (bukan atomic-write) + chmod 0644."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    return path


def main():
    entry = validate_entry(assemble_entry())
    write_entry(entry, resolve_output_dir())


if __name__ == "__main__":
    main()
