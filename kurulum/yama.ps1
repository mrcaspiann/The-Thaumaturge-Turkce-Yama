# The Thaumaturge Türkçe Yama - kurulum / kaldırma
# Kur.bat ve Kaldir.bat bu dosyayı çağırır.
# Yalnızca Content\Paks\~mods içine tek bir dosya ekler ya da onu siler.
# Oyunun kendi dosyalarına ve kayıt (save) dosyalarına dokunmaz.
param(
    [ValidateSet('Kur', 'Kaldir')][string]$Islem = 'Kur',
    [string]$Oyun
)
$ErrorActionPreference = 'Stop'
try { [Console]::OutputEncoding = [Text.Encoding]::UTF8 } catch {}
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$pak = 'Turkce_Yama_P.pak'
$isaret = 'TheThaumaturge\Content\Paks\pakchunk0-Windows.pak'   # oyun klasörünü tanımak için

function Find-Game {
    # 1) Bu klasör ya da üst klasörleri
    $d = $here
    while ($d) {
        if (Test-Path -LiteralPath (Join-Path $d $isaret)) { return $d }
        $d = Split-Path -Parent $d
    }
    # 2) Steam kütüphaneleri
    $steam = (Get-ItemProperty 'HKCU:\Software\Valve\Steam' -ErrorAction SilentlyContinue).SteamPath
    if ($steam) {
        $libs = @($steam)
        $vdf = Join-Path $steam 'steamapps\libraryfolders.vdf'
        if (Test-Path -LiteralPath $vdf) {
            $libs += [regex]::Matches([IO.File]::ReadAllText($vdf), '"path"\s+"([^"]+)"') |
                ForEach-Object { $_.Groups[1].Value -replace '\\\\', '\' }
        }
        foreach ($l in $libs) {
            $g = "$l\steamapps\common\The Thaumaturge" -replace '/', '\'
            if (Test-Path -LiteralPath "$g\$isaret") { return $g }
        }
    }
    # 3) Sor
    Write-Host 'Oyun klasörü bulunamadı.' -ForegroundColor Yellow
    return (Read-Host 'The Thaumaturge klasörünün yolunu yapıştırın').Trim('" ')
}

try {
    if (-not $Oyun) { $Oyun = Find-Game }
    if (-not $Oyun -or -not (Test-Path -LiteralPath (Join-Path $Oyun $isaret))) { throw "Bu klasörde The Thaumaturge bulunamadı: $Oyun" }
    Write-Host "Oyun klasörü: $Oyun"
    if (Get-Process -Name 'TheThaumaturge*' -ErrorAction SilentlyContinue) { throw 'Oyun çalışıyor. Önce oyunu kapatın.' }

    $mods = Join-Path $Oyun 'TheThaumaturge\Content\Paks\~mods'
    $hedef = Join-Path $mods $pak

    if ($Islem -eq 'Kur') {
        $src = Join-Path $here "dosyalar\$pak"
        if (-not (Test-Path -LiteralPath $src)) { throw "dosyalar\$pak yok. Zip'i tamamen çıkarın." }
        New-Item -ItemType Directory -Force $mods | Out-Null
        Copy-Item -LiteralPath $src $hedef -Force
        if ((Get-FileHash -LiteralPath $src).Hash -ne (Get-FileHash -LiteralPath $hedef).Hash) { throw 'Dosya doğru kopyalanamadı.' }
        Write-Host "`nTürkçe yama kuruldu!" -ForegroundColor Green
        Write-Host 'Oyunda metin dili English olarak kalmalı (yama İngilizcenin yerine geçer).' -ForegroundColor Yellow
    } else {
        if (Test-Path -LiteralPath $hedef) {
            Remove-Item -LiteralPath $hedef -Force
            # ~mods klasörü yalnızca boşsa silinir (başka modlarınız olabilir)
            if (-not (Get-ChildItem -LiteralPath $mods -Force)) { Remove-Item -LiteralPath $mods }
            Write-Host "`nTürkçe yama kaldırıldı." -ForegroundColor Green
        } else { Write-Host 'Yama zaten kurulu değil.' }
    }
} catch {
    Write-Host "`nHATA: $($_.Exception.Message)" -ForegroundColor Red
    if ($_.Exception -is [UnauthorizedAccessException]) { Write-Host 'Dosyaya sağ tıklayıp "Yönetici olarak çalıştır" ile deneyin.' }
    exit 1
}
