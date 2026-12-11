"""Normalisasi teks untuk pencocokan tanpa merusak offset evidence.

Bagian Agil (pra-pemrosesan). Teks mentah tidak pernah diubah; fungsi di sini membuat
representasi turunan:

- ``match_view``: casefold + pembersihan HTML/zero-width dengan panjang yang SAMA
  dengan teks asli, sehingga span hasil pencocokan langsung valid pada teks mentah.
- ``clean_display``: teks rapi (spasi ganda dihapus) untuk tampilan dan kunci duplikat.
- ``split_sentences``: memecah deskripsi lowongan menjadi kalimat dalam bentuk span,
  tanpa memotong tanda baca teknologi seperti Node.js, .NET, C++, dan C#.
"""

from __future__ import annotations

import html
import re

_ENTITY = re.compile(r"&(?:[A-Za-z]{2,8}|#\d{1,6}|#x[0-9A-Fa-f]{1,6});?")
_SPACE_LIKE = {
    " ", " ", " ", " ", " ", " ", " ",
    "​", "‌", "‍", "⁠", "﻿", "\t", "\r", "\n",
}
_SAME_LENGTH_PUNCT = {
    "‘": "'", "’": "'", "“": '"', "”": '"',
    "–": "-", "—": "-", "−": "-",
}


def _decode_entities_same_length(text: str) -> str:
    def replace(match: re.Match) -> str:
        token = match.group()
        decoded = html.unescape(token)
        if decoded == token or len(decoded) > len(token):
            return token
        decoded = "".join(" " if ch in _SPACE_LIKE else ch for ch in decoded)
        return decoded + " " * (len(token) - len(decoded))

    return _ENTITY.sub(replace, text)


def match_view(text: str) -> str:
    """Casefold per karakter dengan panjang tetap; dipakai hanya untuk pencocokan."""
    text = _decode_entities_same_length(text)
    out = []
    for ch in text:
        if ch in _SPACE_LIKE:
            out.append(" ")
            continue
        ch = _SAME_LENGTH_PUNCT.get(ch, ch)
        low = ch.lower()
        out.append(low if len(low) == 1 else ch)
    view = "".join(out)
    assert len(view) == len(text)
    return view


_MULTISPACE = re.compile(r"\s+")


def clean_display(text: str) -> str:
    """Teks bersih untuk tampilan: entitas HTML di-decode, spasi ganda dihapus."""
    decoded = html.unescape(text)
    decoded = "".join(" " if ch in _SPACE_LIKE else _SAME_LENGTH_PUNCT.get(ch, ch) for ch in decoded)
    return _MULTISPACE.sub(" ", decoded).strip()


def dedup_key(text: str) -> str:
    """Kunci duplikat: casefold + spasi dirapikan + tanda baca tepi dibuang."""
    return clean_display(text).casefold().strip(" .;,-")


# Singkatan yang titiknya bukan akhir kalimat.
_ABBREVIATIONS = {
    "e.g", "i.e", "eg", "ie", "etc", "dll", "dsb", "dst", "min", "max", "no", "vs",
    "approx", "mr", "ms", "mrs", "dr", "sr", "jr", "pt", "tbk", "jl", "sdn", "bhd",
    "inc", "co", "ltd", "corp", "yrs", "yr", "exp", "s.kom", "kab", "kec", "st",
}
_BOUNDARY = re.compile(
    r"(?<=[.!?;])\s+"            # akhir kalimat diikuti spasi
    r"|\s*[•·▪●■◦‣⁃]\s*"  # bullet
    r"|\s*[\r\n]+\s*"            # baris baru
)
_ALNUM = re.compile(r"[0-9A-Za-zÀ-ɏ]")


def _ends_with_abbreviation(text: str, end: int) -> bool:
    head = text[:end].rstrip()
    if not head.endswith("."):
        return False
    word = re.search(r"([A-Za-z][A-Za-z.]*)\.$", head)
    return bool(word) and word.group(1).lower() in _ABBREVIATIONS


def split_sentences(text: str) -> list[tuple[int, int]]:
    """Kembalikan span (start, end) kalimat pada ``text`` tanpa mengubah karakter."""
    spans, start = [], 0
    for boundary in _BOUNDARY.finditer(text):
        if boundary.start() <= start:  # pemisah di awal teks, mis. bullet pertama
            start = max(start, boundary.end())
            continue
        if _ends_with_abbreviation(text, boundary.start()):
            continue
        spans.append((start, boundary.start()))
        start = boundary.end()
    spans.append((start, len(text)))

    result = []
    for begin, end in spans:
        while begin < end and text[begin].isspace():
            begin += 1
        while end > begin and text[end - 1].isspace():
            end -= 1
        if len(_ALNUM.findall(text[begin:end])) >= 2:
            result.append((begin, end))
    return result
