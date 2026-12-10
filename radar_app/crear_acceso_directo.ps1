# Crea el icono "Radar WhaleXtreet" en el escritorio. Uso: powershell -ExecutionPolicy Bypass -File crear_acceso_directo.ps1
$aqui = Split-Path -Parent $MyInvocation.MyCommand.Path
$pyw = Join-Path (Split-Path -Parent (Split-Path -Parent $aqui)) "qwen3tts\.venv\Scripts\pythonw.exe"
$lnk = Join-Path ([Environment]::GetFolderPath("Desktop")) "Radar WhaleXtreet.lnk"
$s = (New-Object -ComObject WScript.Shell).CreateShortcut($lnk)
$s.TargetPath = $pyw
$s.Arguments = '"' + (Join-Path $aqui "radar_app.pyw") + '"'
$s.WorkingDirectory = $aqui
$s.Description = "Informe de virales + crear videos"
$s.Save()
Write-Output "Creado: $lnk -> $pyw"
