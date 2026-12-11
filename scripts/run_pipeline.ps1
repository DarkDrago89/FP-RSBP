# Menjalankan seluruh pipeline FP-RSBP dari root repo.
# Pakai: powershell -ExecutionPolicy Bypass -File scripts\run_pipeline.ps1 [-Offline]
# -Offline : lewati tahap yang membutuhkan Neo4j (import, integrity Neo4j, write-back metrik).
param([switch]$Offline)
$ErrorActionPreference = "Stop"
$env:PYTHONIOENCODING = "utf-8"
$py = ".\.venv\Scripts\python.exe"

function Invoke-Step([string]$name, [string[]]$arguments) {
    Write-Host "== $name" -ForegroundColor Cyan
    & $py -m rsbp @arguments | Out-Null
    if ($LASTEXITCODE -ne 0) { throw "Tahap '$name' gagal (exit $LASTEXITCODE)." }
}

Invoke-Step "Agil: audit Mendeley" @("audit")
Invoke-Step "Agil: pra-pemrosesan" @("preprocess")
if (-not (Test-Path "data\annotation\split.csv")) { Invoke-Step "Agil: split evaluasi" @("eval-split") }
Invoke-Step "Andie: validasi taksonomi" @("check-taxonomy")
Invoke-Step "Pradipta: ekstraksi" @("extract")
Invoke-Step "Pradipta: istilah belum terpetakan" @("unmapped", "--top", "150")

if ($Offline) {
    Invoke-Step "Hisyam: integritas CSV" @("integrity", "--offline")
    Invoke-Step "Hisyam: inferensi offline" @("infer", "--offline")
    Invoke-Step "Maulana: analisis jaringan" @("network")
} else {
    if (-not $env:NEO4J_PASSWORD) {
        $line = Get-Content -LiteralPath .env | Where-Object { $_.StartsWith("NEO4J_PASSWORD=") }
        $env:NEO4J_PASSWORD = $line.Substring(15)
    }
    Invoke-Step "Hisyam: import Neo4j (2x, uji idempoten)" @("import", "--twice")
    Invoke-Step "Hisyam: integritas graf" @("integrity")
    Invoke-Step "Hisyam: inferensi + kueri uji" @("infer")
    Invoke-Step "Maulana: analisis jaringan + tulis ke Neo4j" @("network", "--write-neo4j")
}
Write-Host "Selesai. Lihat folder reports\ dan data\processed\." -ForegroundColor Green
