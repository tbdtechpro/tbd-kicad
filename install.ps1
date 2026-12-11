<#
tbd-kicad installer for Windows PowerShell 5.1 and PowerShell 7 (also Linux and macOS). From the cloned folder:
    powershell -ExecutionPolicy Bypass -File .\install.ps1              interactive prompt
    powershell -ExecutionPolicy Bypass -File .\install.ps1 install      one command, then exit (add -Yes to skip questions)
It adds the TBD_KICAD_DIR path variable and one 'tbd' row to each global library table, and backs up every file first.
#>
param([string]$Command = '', [string]$Argument = '', [switch]$Yes)
$ErrorActionPreference = 'Stop'
$script:Here = $PSScriptRoot.Replace('\', '/')
$script:Cfg = $null
$script:Stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$script:Ok = $true
$OnWindows = ($env:OS -eq 'Windows_NT')
$SymUri = '${TBD_KICAD_DIR}/lib/tbd.kicad_sym'
$FpUri = '${TBD_KICAD_DIR}/lib/tbd.pretty'
$RowRe = '^\s*\(lib\s*\(name\s*"?tbd"?\)'
$VarRe = '"TBD_KICAD_DIR"\s*:\s*"(?:[^"\\]|\\.)*"'

function Good($m) { Write-Host '  ok    ' -ForegroundColor Green -NoNewline; Write-Host $m }
function Note($m) { Write-Host '  note  ' -ForegroundColor Yellow -NoNewline; Write-Host $m }
function Bad($m)  { Write-Host '  no    ' -ForegroundColor Red -NoNewline; Write-Host $m }
function Fail($m) { Write-Host 'Error: ' -ForegroundColor Red -NoNewline; Write-Host $m; $script:Ok = $false }

function Confirm-It($q) {
    if ($Yes) { return $true }
    $r = Read-Host "$q [Y/n]"
    if ($null -eq $r) { return $false }
    return ($r.Trim() -match '^(y|yes)?$')
}

# ---------------------------------------------------------------- finding KiCad
function Get-Configs {
    if ($env:KICAD_CONFIG_HOME) { $roots = @($env:KICAD_CONFIG_HOME) }
    elseif ($OnWindows) { $roots = @((Join-Path $env:APPDATA 'kicad')) }
    elseif (Test-Path "$HOME/Library/Preferences") { $roots = @("$HOME/Library/Preferences/kicad") }
    else { $roots = @("$HOME/.config/kicad", "$HOME/.var/app/org.kicad.KiCad/config/kicad", "$HOME/snap/kicad/current/.config/kicad") }
    foreach ($r in $roots) {
        if (-not (Test-Path -LiteralPath $r)) { continue }
        Get-ChildItem -LiteralPath $r -Directory | Where-Object {
            $_.Name -match '^\d+\.\d+$' -and ([version]$_.Name).Major -ge 9 -and (Test-Path -LiteralPath (Join-Path $_.FullName 'kicad_common.json'))
        } | Sort-Object { [version]$_.Name } -Descending
    }
}

function Find-KiCad {
    if ($script:Cfg) { return $true }
    $c = @(Get-Configs | Sort-Object { [version]$_.Name } -Descending)
    if ($c.Count) { $script:Cfg = $c[0].FullName; return $true }
    Fail 'no KiCad 9 (or newer) settings found.'
    Write-Host 'Start KiCad once, open the Symbol Editor and the Footprint Editor so it creates its library lists, close it and try again.'
    Write-Host 'Settings somewhere unusual? Set KICAD_CONFIG_HOME to the folder that holds the version folders.'
    return $false
}

function Get-Ver { Split-Path $script:Cfg -Leaf }
function Get-Cfg($n) { Join-Path $script:Cfg $n }

function Test-Closed {                              # KiCad rewrites its settings when it closes, which would undo ours
    while (Get-Process -Name kicad, eeschema, pcbnew -ErrorAction SilentlyContinue) {
        Write-Host 'KiCad is open. It would overwrite the change when it closes.' -ForegroundColor Yellow
        if ($Yes) { Fail 'close KiCad and run this again.'; return $false }
        $r = Read-Host 'Close it, then press Enter (or type q to cancel)'
        if ($null -eq $r -or $r -match '^q') { Write-Host 'Cancelled.'; return $false }
    }
    return $true
}

# ---------------------------------------------------------------- editing KiCad's files
function Read-Text($f) { [IO.File]::ReadAllText($f) }

function Write-Text($f, $text) {                    # back up, then write as UTF-8 without a BOM
    if ((Read-Text $f) -ceq $text) { return }
    Copy-Item -LiteralPath $f -Destination "$f.tbd-backup-$($script:Stamp)"
    [IO.File]::WriteAllText($f, $text, (New-Object Text.UTF8Encoding $false))
}

function Get-Var($text) {
    $j = ConvertFrom-Json $text
    if ($j.environment -and $j.environment.vars -and $j.environment.vars.PSObject.Properties['TBD_KICAD_DIR']) { return [string]$j.environment.vars.TBD_KICAD_DIR }
    return ''
}

# The JSON is edited as text so that nothing else in the file changes; the result is parsed again before it is used.
function Set-Var($text, $value) {
    $pair = '"TBD_KICAD_DIR": "' + $value.Replace('\', '\\').Replace('"', '\"') + '"'
    $m = [regex]::Match($text, $VarRe)
    if ($m.Success) { $new = $text.Remove($m.Index, $m.Length).Insert($m.Index, $pair) }
    else {
        $m = [regex]::Match($text, '("environment"\s*:\s*\{\s*"vars"\s*:\s*)(null|\{\s*\}|\{)')
        if (-not $m.Success) { return $null }
        $g = $m.Groups[2]
        if ($g.Value -eq '{') { $new = $text.Insert($g.Index + 1, "`n      $pair,") }
        else { $new = $text.Remove($g.Index, $g.Length).Insert($g.Index, "{`n      $pair`n    }") }
    }
    try { if ((Get-Var $new) -ceq $value) { return $new } } catch { }
    return $null
}

function Remove-Var($text) {
    $new = [regex]::Replace($text, ',\s*' + $VarRe, '')
    if ($new -ceq $text) { $new = [regex]::Replace($text, $VarRe + '\s*,?\s*', '') }
    try { if ((Get-Var $new) -eq '') { return $new } } catch { }
    return $null
}

function Get-Row($f) {
    if (-not (Test-Path -LiteralPath $f)) { return '' }
    return [string](@([IO.File]::ReadAllLines($f) | Where-Object { $_ -match $RowRe }) -join "`n")
}

function Get-Table($f, $row) {                      # the table without our row, then $row if given; $null if the layout is unfamiliar
    $lines = @([IO.File]::ReadAllLines($f) | Where-Object { $_ -notmatch $RowRe })
    $last = $lines.Count - 1
    while ($last -ge 0 -and -not $lines[$last].Trim()) { $last-- }
    if ($last -lt 1 -or $lines[$last].Trim() -ne ')') { return $null }
    $out = @($lines[0..($last - 1)])
    if ($row) { $out += $row }
    $out += $lines[$last]
    return ($out -join "`n") + "`n"
}

function New-Row($uri) { '  (lib (name "tbd")(type "KiCad")(uri "' + $uri + '")(options "")(descr "tbd-kicad parts library"))' }

# ---------------------------------------------------------------- commands
function Invoke-Status {
    if (-not (Find-KiCad)) { return }
    Write-Host ''
    Write-Host "KiCad $(Get-Ver)  $($script:Cfg)"
    Write-Host "Library  $($script:Here)"
    $all = $true
    if (Test-Path -LiteralPath "$($script:Here)/lib/tbd.kicad_sym") { Good 'library files are here' } else { Bad 'lib/tbd.kicad_sym is missing: is this the whole repository?'; $all = $false }
    $now = Get-Var (Read-Text (Get-Cfg 'kicad_common.json'))
    if ($now.Replace('\', '/') -eq $script:Here) { Good 'path variable TBD_KICAD_DIR' }
    elseif ($now) { Bad "TBD_KICAD_DIR points somewhere else: $now"; $all = $false }
    else { Bad 'path variable TBD_KICAD_DIR is not set'; $all = $false }
    foreach ($t in @(@('sym', 'symbol library', $SymUri), @('fp', 'footprint library', $FpUri))) {
        $f = Get-Cfg "$($t[0])-lib-table"
        $r = Get-Row $f
        if ($r -and $r.Contains($t[2])) { Good $t[1] }
        elseif ($r) { Bad "$($t[1]) 'tbd' points somewhere else"; $all = $false }
        elseif (Test-Path -LiteralPath $f) { Bad "$($t[1]) is not added"; $all = $false }
        else { Bad "$($t[1]): KiCad has not made its list yet"; $all = $false }
    }
    if ($env:TBD_KICAD_DIR -and $env:TBD_KICAD_DIR.Replace('\', '/') -ne $script:Here) { Note "your system also sets TBD_KICAD_DIR=$($env:TBD_KICAD_DIR), and that one wins" }
    if ($all) { Write-Host 'Installed.' -ForegroundColor Green -NoNewline; Write-Host " In KiCad, search for 'tbd' when you add a part." }
    else { Write-Host 'Not fully installed. Type install to set it up.' }
}

function Invoke-Install {
    if (-not (Find-KiCad)) { return }
    if (-not (Test-Path -LiteralPath "$($script:Here)/lib/tbd.kicad_sym")) { Fail "lib/tbd.kicad_sym is not in $($script:Here). Run this from the cloned tbd-kicad folder."; return }
    $new = @{}
    foreach ($t in @(@('sym', 'Symbol Editor', $SymUri), @('fp', 'Footprint Editor', $FpUri))) {
        $f = Get-Cfg "$($t[0])-lib-table"
        if (-not (Test-Path -LiteralPath $f)) { Fail "KiCad has not made its $($t[0])-lib-table yet. Open KiCad's $($t[1]) once, accept the default libraries, close KiCad and try again."; return }
        $new[$f] = Get-Table $f (New-Row $t[2])
        if (-not $new[$f]) { Fail "$f is not laid out as expected, so it was left alone. See 'Installing by hand' in the README."; return }
        $r = Get-Row $f
        if ($r -and -not $r.Contains('${TBD_KICAD_DIR}')) {
            Note "a library called 'tbd' is already in $($t[0])-lib-table:"; Write-Host "        $r"
            if (-not (Confirm-It 'Replace it with this one?')) { Write-Host 'Nothing changed.'; $script:Ok = $false; return }
        }
    }
    $now = Get-Var (Read-Text (Get-Cfg 'kicad_common.json'))
    if ($now -and $now.Replace('\', '/') -ne $script:Here) {
        Note "TBD_KICAD_DIR is now $now"
        if (-not (Confirm-It "Point it at $($script:Here) instead?")) { Write-Host 'Nothing changed.'; $script:Ok = $false; return }
    }
    Write-Host ''
    Write-Host "This will set up KiCad $(Get-Ver) to use the library in:"
    Write-Host "    $($script:Here)"
    Write-Host 'Keep that folder where it is: KiCad reads the parts from it.'
    if (-not (Confirm-It 'Go ahead?')) { Write-Host 'Nothing changed.'; $script:Ok = $false; return }
    if (-not (Test-Closed)) { $script:Ok = $false; return }
    $common = Get-Cfg 'kicad_common.json'                # read again: KiCad may have saved these files as it closed
    $json = Set-Var (Read-Text $common) $script:Here
    if (-not $json) { Fail "could not add the path variable to $common. See 'Installing by hand' in the README. Nothing changed."; return }
    Write-Text $common $json
    foreach ($t in @(@('sym', $SymUri), @('fp', $FpUri))) {
        $f = Get-Cfg "$($t[0])-lib-table"
        $text = Get-Table $f (New-Row $t[1])
        if (-not $text) { Fail "$f changed layout while this was running, so it was left alone."; return }
        Write-Text $f $text
    }
    Invoke-Status
}

function Invoke-Uninstall {
    if (-not (Find-KiCad)) { return }
    Write-Host "This removes tbd-kicad from KiCad $(Get-Ver)'s settings. The files in $($script:Here) stay."
    if (-not (Confirm-It 'Go ahead?')) { Write-Host 'Nothing changed.'; $script:Ok = $false; return }
    if (-not (Test-Closed)) { $script:Ok = $false; return }
    foreach ($t in 'sym', 'fp') {
        $f = Get-Cfg "$t-lib-table"
        $r = Get-Row $f
        if (-not $r) { continue }
        if (-not $r.Contains('${TBD_KICAD_DIR}')) { Note "the 'tbd' row in $t-lib-table is not ours, so it stays"; continue }
        $text = Get-Table $f $null
        if (-not $text) { Fail "$f is not laid out as expected, so it was left alone."; return }
        Write-Text $f $text
    }
    $common = Get-Cfg 'kicad_common.json'
    $text = Read-Text $common
    if (Get-Var $text) {
        $json = Remove-Var $text
        if (-not $json) { Fail "could not remove the path variable from $common."; return }
        Write-Text $common $json
    }
    Write-Host 'Removed.' -ForegroundColor Green -NoNewline; Write-Host ' You can delete the folder now if you like.'
}

function Invoke-Update {
    if (-not (Get-Command git -ErrorAction SilentlyContinue) -or -not (Test-Path -LiteralPath "$($script:Here)/.git")) {
        Write-Host 'This folder was not cloned with git. Download a fresh copy, put it in the same place and you are done.'; $script:Ok = $false; return }
    Write-Host 'Getting the latest parts...'
    $old = $ErrorActionPreference; $ErrorActionPreference = 'Continue'      # git reports progress on stderr
    & git -C $script:Here pull --ff-only
    $code = $LASTEXITCODE; $ErrorActionPreference = $old
    if ($code -eq 0) { Write-Host 'Up to date.' -ForegroundColor Green -NoNewline; Write-Host ' Restart KiCad if it is open.' }
    else { Fail 'git could not update. If you changed files in here, commit or stash them first.' }
}

function Invoke-Use($v) {
    $c = @(Get-Configs)
    if (-not $v) { Write-Host 'KiCad versions found:'; $c | ForEach-Object { Write-Host "    $($_.Name)  $($_.FullName)" }; Write-Host 'Pick one with: use 9.0'; return }
    $p = @($c | Where-Object { $_.Name -eq $v })
    if (-not $p.Count) { Fail "no KiCad $v settings found."; return }
    $script:Cfg = $p[0].FullName; Write-Host "Using KiCad $v."
}

function Show-Help {
    Write-Host @'

  1  install     add the library to KiCad (safe to run again)
  2  status      check what is set up
  3  update      download the latest parts
  4  uninstall   take the library back out of KiCad
     use 9.0     choose a KiCad version, if you have several
  h  help        this list
  q  quit

'@
}

function Invoke-Cmd($c, $a) {
    switch -Regex ($c) {
        '^(1|i|install)$'          { Invoke-Install; break }
        '^(2|s|status)$'           { Invoke-Status; break }
        '^(3|u|update)$'           { Invoke-Update; break }
        '^(4|uninstall|remove)$'   { Invoke-Uninstall; break }
        '^use$'                    { Invoke-Use $a; break }
        '^(h|help|\?)$'            { Show-Help; break }
        default                    { Fail "I don't know '$c'. Type help for the list." }
    }
}

if ($Command) {
    try { Invoke-Cmd $Command $Argument } catch { Fail $_.Exception.Message }
    if ($script:Ok) { exit 0 } else { exit 1 }
}
Write-Host 'tbd-kicad  KiCad symbols, footprints and 3D models'
Show-Help
if (Find-KiCad) { Write-Host "Found KiCad $(Get-Ver). Type 1 to install." }
while ($true) {
    Write-Host 'tbd-kicad> ' -NoNewline
    $line = Read-Host
    if ($null -eq $line) { break }
    $w = @($line.Trim() -split '\s+' | Where-Object { $_ })
    if (-not $w.Count) { continue }
    if ($w[0] -match '^(q|quit|exit)$') { break }
    $a = ''; if ($w.Count -gt 1) { $a = $w[1] }
    try { Invoke-Cmd $w[0] $a } catch { Fail $_.Exception.Message }
}
Write-Host 'Bye.'
