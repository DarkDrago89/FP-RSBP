# 06 — Pasang ulang venv setelah folder diganti nama (7 Des 2026)

**Temuan.** Folder `FP-RSBP-Agil` diganti nama menjadi `FP`. Instalasi editable
(`__editable__.fp_rsbp-0.1.0.pth`) masih menunjuk `FP-RSBP-Agil\src`, sehingga
`import rsbp` gagal dan tes error. Kodenya sendiri tidak bermasalah: 23 tes lulus dengan
`PYTHONPATH=src`.

**Yang dilakukan.**

```powershell
.\.venv\Scripts\python.exe -m pip install --no-deps -e .
```

**Hasil.** Berkas `.pth` sekarang menunjuk `FP\src`, dan 23 tes lulus dengan `.venv`.

**Pelajaran.** Setiap kali folder proyek dipindah atau diganti nama, ulangi perintah di atas.
