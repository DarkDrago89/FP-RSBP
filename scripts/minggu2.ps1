# Alur evaluasi Minggu 2 (Agil). Jalankan dari root folder FP.
#   Tahap 1 (setelah anotasi A dan B kembali):
#     powershell -ExecutionPolicy Bypass -File scripts\minggu2.ps1
#   Tahap 2 (setelah rapat adjudikasi menyimpan data\annotation\anotasi_final.csv):
#     powershell -ExecutionPolicy Bypass -File scripts\minggu2.ps1 -Final
# Skrip berhenti bila validasi gagal, supaya label yang salah ketik tidak terhitung sebagai galat.
param([switch]$Final)
$ErrorActionPreference = "Stop"
$env:PYTHONIOENCODING = "utf-8"
$py = ".\.venv\Scripts\python.exe"

function Invoke-Rsbp([string[]]$arguments) {
    $output = & $py -m rsbp @arguments
    if ($LASTEXITCODE -ne 0) { throw "rsbp $($arguments -join ' ') gagal (exit $LASTEXITCODE)." }
    return ($output -join "`n") | ConvertFrom-Json
}

function Assert-Annotation([string]$file) {
    $check = Invoke-Rsbp @("eval-validate", "--file", $file)
    Write-Host ("{0}: {1}/{2} baris terisi, nama tak dikenal {3}, baris hilang {4}" -f `
        $file, $check.rows_filled, $check.rows, @($check.unknown_names).Count, @($check.missing_entries).Count)
    if (-not $check.ok) {
        $check.unknown_names | Format-Table entry_id, kolom, nama, saran -AutoSize | Out-String | Write-Host
        throw "Perbaiki $file dulu (lihat saran nama di atas), lalu jalankan ulang."
    }
    if ($check.rows_filled -lt $check.rows) { Write-Warning "$file belum terisi semua." }
}

if (-not $Final) {
    Assert-Annotation "data\annotation\anotasi_A.csv"
    Assert-Annotation "data\annotation\anotasi_B.csv"
    $agree = Invoke-Rsbp @("eval-agreement")
    Write-Host "Kesepakatan (F1 berpasangan):" ($agree.pairwise_f1 | ConvertTo-Json -Compress)
    $draft = Invoke-Rsbp @("eval-adjudicate")
    Write-Host "Draf final: $($draft.output); perlu diskusi: $($draft.entries_need_discussion) entri"
    Write-Host "Langkah berikut: rapat adjudikasi, simpan sebagai data\annotation\anotasi_final.csv, lalu -Final." -ForegroundColor Cyan
} else {
    $gold = "data\annotation\anotasi_final.csv"
    if (Select-String -Path $gold -Pattern "DISKUSI" -Quiet) { throw "$gold masih memuat tanda DISKUSI." }
    Assert-Annotation $gold
    $scores = Invoke-Rsbp @("eval-score", "--gold", $gold)
    Write-Host "Micro-F1 split test:" $scores.test.micro_entity.f1
    $tables = Invoke-Rsbp @("eval-tables")
    Write-Host "Tabel bab tersimpan di $($tables.output). Serahkan reports\evaluation\errors.csv ke Pradipta." -ForegroundColor Green
}
