param([string]$Deck, [string]$OutDir, [string]$Slides = "")
# Render slides of a .pptx to PNG via PowerPoint COM (read-only open, no window).
$ErrorActionPreference = "Stop"
New-Item -ItemType Directory -Force $OutDir | Out-Null
$app = New-Object -ComObject PowerPoint.Application
try {
    $pres = $app.Presentations.Open((Resolve-Path $Deck).Path, -1, 0, 0)  # ReadOnly, Untitled=false, WithWindow=false
    $want = @()
    if ($Slides) { $want = $Slides.Split(",") | ForEach-Object { [int]$_ } }
    foreach ($s in $pres.Slides) {
        if ($want.Count -gt 0 -and -not ($want -contains $s.SlideIndex)) { continue }
        $f = Join-Path $OutDir ("s{0:D2}.png" -f $s.SlideIndex)
        $s.Export($f, "PNG", 1600, 900)
    }
    $pres.Close()
} finally { $app.Quit() }
Get-ChildItem $OutDir -Filter *.png | Select-Object -ExpandProperty Name
