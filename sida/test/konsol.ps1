# Öppnar sidan i headless Edge på några adresser och visar konsolrader (fel och console.*).
# Kör: powershell -File sida\test\konsol.ps1 [adress ...]     Utan adresser: alla huvudvyer.
param([Parameter(ValueFromRemainingArguments = $true)][string[]]$Adresser)
if (-not $Adresser) { $Adresser = @("#/uppgifter/kalla", "#/uppgifter/kapitel", "#/uppgifter/tentan", "#/schema") }
$E = "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
$T = Join-Path $env:TEMP "tentasida-konsol"
New-Item -ItemType Directory -Force $T | Out-Null
$U = "file:///" + ((Resolve-Path (Join-Path $PSScriptRoot "..\index.html")).Path -replace '\\', '/' -replace ' ', '%20')
$fel = 0
foreach ($h in $Adresser) {
  Start-Process -FilePath $E -ArgumentList "--headless=new", "--disable-gpu", "--user-data-dir=$T\prof", "--enable-logging=stderr", "--v=0", "--virtual-time-budget=3000", "--dump-dom", "$U$h" -RedirectStandardError "$T\err.txt" -RedirectStandardOutput "$T\dom.html" -Wait -NoNewWindow
  # Bara rader från sidan själv (file://), inte från webbläsarens egna tillägg.
  $rader = @(Select-String -Path "$T\err.txt" -Pattern "CONSOLE|Uncaught" | Where-Object { $_.Line -notmatch "source: chrome-extension:" })
  "{0,-28} {1} konsolrader" -f $h, $rader.Count
  $rader | ForEach-Object { "    " + $_.Line }
  $fel += $rader.Count
}
if ($fel) { exit 1 }
