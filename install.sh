#!/usr/bin/env bash
# tbd-kicad installer for Linux and macOS. Run it from the cloned folder:
#     ./install.sh                  interactive prompt
#     ./install.sh install          one command, then exit (add --yes to skip questions)
# Windows: use install.ps1. Native zsh: ./install.zsh (the same code; this file runs in either shell).
# It adds the TBD_KICAD_DIR path variable and one 'tbd' row to each global library table, and backs up every file first.

TBD_HERE=${TBD_HERE:-$(cd "$(dirname "$0")" && pwd -P)}
YES=0
CFG=''
MARK="$(date +%Y%m%d-%H%M%S)"

if [ -t 1 ] && [ -z "${NO_COLOR:-}" ]; then
    B=$(printf '\033[1m'); G=$(printf '\033[32m'); Y=$(printf '\033[33m'); R=$(printf '\033[31m'); D=$(printf '\033[2m'); N=$(printf '\033[0m')
else
    B=''; G=''; Y=''; R=''; D=''; N=''
fi
say()  { printf '%s\n' "$*"; }
good() { printf '  %s\n' "${G}ok${N}    $*"; }
warn() { printf '  %s\n' "${Y}note${N}  $*"; }
bad()  { printf '  %s\n' "${R}no${N}    $*"; }
fail() { printf '%s\n' "${R}Error:${N} $*" >&2; return 1; }

confirm() {                                         # confirm "question" -> yes by default
    [ "$YES" = 1 ] && return 0
    printf '%s [Y/n] ' "$1"
    IFS= read -r reply || { say; return 1; }
    case $reply in ''|[Yy]|[Yy][Ee][Ss]) return 0 ;; *) return 1 ;; esac
}

# ---------------------------------------------------------------- finding KiCad
config_roots() {
    if [ -n "${KICAD_CONFIG_HOME:-}" ]; then printf '%s\n' "$KICAD_CONFIG_HOME"; return; fi
    case $(uname -s) in
        Darwin) printf '%s\n' "$HOME/Library/Preferences/kicad" ;;
        *) printf '%s\n' "${XDG_CONFIG_HOME:-$HOME/.config}/kicad" "$HOME/.var/app/org.kicad.KiCad/config/kicad" \
                         "$HOME/snap/kicad/current/.config/kicad" ;;
    esac
}

list_configs() {                                    # every KiCad 9 or newer settings folder, newest version first
    config_roots | while IFS= read -r root; do
        [ -d "$root" ] || continue
        for d in "$root"/*; do
            v=${d##*/}
            case $v in *[!0-9.]*|.*|*.|*.*.*) continue ;; [0-9]*.[0-9]*) ;; *) continue ;; esac
            [ "${v%%.*}" -ge 9 ] && [ -f "$d/kicad_common.json" ] && printf '%s\t%s\n' "$v" "$d"
        done
    done | sort -t . -k1,1nr -k2,2nr | cut -f2-
}

find_kicad() {
    [ -n "$CFG" ] && return 0
    CFG=$(list_configs | head -n 1)
    [ -n "$CFG" ] && return 0
    fail "no KiCad 9 (or newer) settings found."
    say "Start KiCad once, open the Symbol Editor and the Footprint Editor so it creates its library lists, close it and try again."
    say "Settings somewhere unusual? Set KICAD_CONFIG_HOME to the folder that holds the version folders."
    return 1
}

kicad_running() {
    command -v pgrep >/dev/null 2>&1 || return 1
    pgrep -x kicad >/dev/null 2>&1 || pgrep -x KiCad >/dev/null 2>&1 || pgrep -x eeschema >/dev/null 2>&1 || pgrep -x pcbnew >/dev/null 2>&1
}

closed_kicad() {                                    # KiCad rewrites its settings when it closes, which would undo ours
    while kicad_running; do
        say "${Y}KiCad is open.${N} It would overwrite the change when it closes."
        [ "$YES" = 1 ] && { fail "close KiCad and run this again."; return 1; }
        printf 'Close it, then press Enter (or type q to cancel): '
        IFS= read -r reply || return 1
        case $reply in [Qq]*) say "Cancelled."; return 1 ;; esac
    done
    return 0
}

# ---------------------------------------------------------------- editing KiCad's files
py() {                                              # a Python 3 to read and write JSON with, if there is one
    for c in python3 /Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/Current/bin/python3; do
        # on a Mac without the developer tools, /usr/bin/python3 is a stub that opens an install window: do not touch it
        if [ "$c" = python3 ] && [ "$(uname -s)" = Darwin ] && [ "$(command -v python3)" = /usr/bin/python3 ] \
           && ! xcode-select -p >/dev/null 2>&1; then continue; fi
        command -v "$c" >/dev/null 2>&1 && "$c" -c '' >/dev/null 2>&1 && { printf '%s' "$c"; return 0; }
    done
    return 1
}

PYCODE='
import json, sys
act, path = sys.argv[1:3]
with open(path, encoding="utf-8") as fh: d = json.load(fh)
env = d.get("environment")
if not isinstance(env, dict): env = d["environment"] = {}
v = env.get("vars")
if not isinstance(v, dict): v = {}
if act == "get": print(v.get("TBD_KICAD_DIR", "")); sys.exit()
if act == "set": v["TBD_KICAD_DIR"] = sys.argv[3]
else: v.pop("TBD_KICAD_DIR", None)
env["vars"] = v
json.dump(d, sys.stdout, indent=2, ensure_ascii=False); print()
'
json_var() {                                        # json_var get|set|del FILE [VALUE]; set and del print the new file
    if p=$(py); then PYTHONIOENCODING=utf-8 "$p" -c "$PYCODE" "$@"; return; fi
    command -v jq >/dev/null 2>&1 || { fail "this needs python3 or jq; please install one of them."; return 1; }
    case $1 in
        get) jq -r '.environment.vars.TBD_KICAD_DIR // ""' "$2" ;;
        set) jq --arg v "$3" '.environment.vars = ((.environment.vars // {}) + {TBD_KICAD_DIR: $v})' "$2" ;;
        del) jq '.environment.vars = ((.environment.vars // {}) | del(.TBD_KICAD_DIR))' "$2" ;;
    esac
}

put() {                                             # put NEWFILE TARGET: back up the target, then replace its contents
    if cmp -s "$1" "$2"; then return 0; fi
    cp -p "$2" "$2.tbd-backup-$MARK" && cat "$1" > "$2"
}

LIBRE='^[[:space:]]*[(]lib[[:space:]]*[(]name[[:space:]]*"?tbd"?[)]'
row_of() { grep -E "$LIBRE" "$1" 2>/dev/null; }

table_ok() {                                        # only touch a table laid out the way KiCad writes it
    [ -f "$1" ] && awk 'NF { l = $0; n++ } END { gsub(/[ \t\r]/, "", l); exit !(n > 1 && l == ")") }' "$1"
}

new_table() {                                       # new_table FILE [ROW]: the table without our row, then ROW if given
    ROW="${2:-}" RE="$LIBRE" awk '
        { sub(/\r$/, "") } $0 ~ ENVIRON["RE"] { next } { line[++n] = $0; if ($0 ~ /[^ \t]/) last = n }
        END { for (i = 1; i < last; i++) print line[i]; if (ENVIRON["ROW"] != "") print ENVIRON["ROW"]; print line[last] }' "$1"
}

SYM_URI='${TBD_KICAD_DIR}/lib/tbd.kicad_sym'
FP_URI='${TBD_KICAD_DIR}/lib/tbd.pretty'
row() { printf '  (lib (name "tbd")(type "KiCad")(uri "%s")(options "")(descr "tbd-kicad parts library"))' "$1"; }

# ---------------------------------------------------------------- commands
cmd_status() {
    find_kicad || return 1
    say; say "${B}KiCad ${CFG##*/}${N}  ${D}$CFG${N}"; say "${B}Library${N}  ${D}$TBD_HERE${N}"
    if [ -f "$TBD_HERE/lib/tbd.kicad_sym" ]; then good "library files are here"; else bad "lib/tbd.kicad_sym is missing: is this the whole repository?"; fi
    now=$(json_var get "$CFG/kicad_common.json") || return 1
    all=1
    if [ "$now" = "$TBD_HERE" ]; then good "path variable TBD_KICAD_DIR"
    elif [ -n "$now" ]; then bad "TBD_KICAD_DIR points somewhere else: $now"; all=0
    else bad "path variable TBD_KICAD_DIR is not set"; all=0; fi
    for t in sym fp; do
        [ $t = sym ] && { what='symbol library'; uri=$SYM_URI; } || { what='footprint library'; uri=$FP_URI; }
        r=$(row_of "$CFG/$t-lib-table")
        case $r in
            *"$uri"*) good "$what" ;;
            '') if [ -f "$CFG/$t-lib-table" ]; then bad "$what is not added"; else bad "$what: KiCad has not made its list yet"; fi; all=0 ;;
            *) bad "$what 'tbd' points somewhere else"; all=0 ;;
        esac
    done
    if [ -n "${TBD_KICAD_DIR:-}" ] && [ "$TBD_KICAD_DIR" != "$TBD_HERE" ]; then
        warn "your shell also sets TBD_KICAD_DIR=$TBD_KICAD_DIR, and that one wins"; fi
    if [ $all = 1 ]; then say "${G}Installed.${N} In KiCad, search for 'tbd' when you add a part."; else say "Not fully installed. Type ${B}install${N} to set it up."; fi
    return 0
}

cmd_install() {
    find_kicad || return 1
    [ -f "$TBD_HERE/lib/tbd.kicad_sym" ] || { fail "lib/tbd.kicad_sym is not in $TBD_HERE. Run this from the cloned tbd-kicad folder."; return 1; }
    for t in sym fp; do
        f="$CFG/$t-lib-table"
        [ $t = sym ] && ed='Symbol Editor' || ed='Footprint Editor'
        [ -f "$f" ] || { fail "KiCad has not made its $t-lib-table yet. Open KiCad's $ed once, accept the default libraries, close KiCad and try again."; return 1; }
        table_ok "$f" || { fail "$f is not laid out as expected, so it was left alone. See 'Installing by hand' in the README."; return 1; }
        r=$(row_of "$f")
        case $r in
            ''|*'${TBD_KICAD_DIR}'*) ;;
            *) warn "a library called 'tbd' is already in $t-lib-table:"; say "        $r"
               confirm "Replace it with this one?" || { say "Nothing changed."; return 1; } ;;
        esac
    done
    now=$(json_var get "$CFG/kicad_common.json") || return 1
    if [ -n "$now" ] && [ "$now" != "$TBD_HERE" ]; then
        warn "TBD_KICAD_DIR is now $now"; confirm "Point it at $TBD_HERE instead?" || { say "Nothing changed."; return 1; }; fi
    say; say "This will set up KiCad ${CFG##*/} to use the library in:"; say "    $TBD_HERE"; say "Keep that folder where it is: KiCad reads the parts from it."
    confirm "Go ahead?" || { say "Nothing changed."; return 1; }
    closed_kicad || return 1
    tmp=$(mktemp -d) || return 1
    if json_var set "$CFG/kicad_common.json" "$TBD_HERE" > "$tmp/json" && [ -s "$tmp/json" ] &&
       new_table "$CFG/sym-lib-table" "$(row "$SYM_URI")" > "$tmp/sym" && table_ok "$tmp/sym" &&
       new_table "$CFG/fp-lib-table" "$(row "$FP_URI")" > "$tmp/fp" && table_ok "$tmp/fp" &&
       { [ "$now" = "$TBD_HERE" ] || put "$tmp/json" "$CFG/kicad_common.json"; } &&
       put "$tmp/sym" "$CFG/sym-lib-table" && put "$tmp/fp" "$CFG/fp-lib-table"
    then rc=0; else rc=1; fi
    rm -rf "$tmp"
    [ $rc = 0 ] || { fail "could not write KiCad's settings. Any file already changed has a copy ending .tbd-backup-$MARK"; return 1; }
    cmd_status
}

cmd_uninstall() {
    find_kicad || return 1
    say "This removes tbd-kicad from KiCad ${CFG##*/}'s settings. The files in $TBD_HERE stay."
    confirm "Go ahead?" || { say "Nothing changed."; return 1; }
    closed_kicad || return 1
    tmp=$(mktemp -d) || return 1
    rc=0
    for t in sym fp; do
        f="$CFG/$t-lib-table"
        [ -n "$(row_of "$f")" ] || continue
        case $(row_of "$f") in *'${TBD_KICAD_DIR}'*) ;; *) warn "the 'tbd' row in $t-lib-table is not ours, so it stays"; continue ;; esac
        if table_ok "$f" && new_table "$f" > "$tmp/$t" && table_ok "$tmp/$t"; then put "$tmp/$t" "$f" || rc=1; else rc=1; fi
    done
    now=$(json_var get "$CFG/kicad_common.json") || rc=1
    if [ -n "$now" ]; then
        if json_var del "$CFG/kicad_common.json" > "$tmp/json" && [ -s "$tmp/json" ]; then put "$tmp/json" "$CFG/kicad_common.json" || rc=1; else rc=1; fi
    fi
    rm -rf "$tmp"
    [ $rc = 0 ] && say "${G}Removed.${N} You can delete the folder now if you like." || fail "something could not be removed; nothing else was touched."
}

cmd_update() {
    if ! command -v git >/dev/null 2>&1 || [ ! -d "$TBD_HERE/.git" ]; then
        say "This folder was not cloned with git. Download a fresh copy, put it in the same place and you are done."; return 1; fi
    say "Getting the latest parts..."
    if git -C "$TBD_HERE" pull --ff-only; then say "${G}Up to date.${N} Restart KiCad if it is open."
    else fail "git could not update. If you changed files in here, commit or stash them first."; fi
}

cmd_use() {
    [ -n "${1:-}" ] || { say "KiCad versions found:"; list_configs | while IFS= read -r d; do say "    ${d##*/}  ${D}$d${N}"; done; say "Pick one with: use 9.0"; return 0; }
    pick=$(list_configs | grep -E "/$(printf '%s' "$1" | sed 's/[.]/[.]/g')\$" | head -n 1)
    [ -n "$pick" ] || { fail "no KiCad $1 settings found."; return 1; }
    CFG=$pick; say "Using KiCad $1."
}

cmd_help() {
    cat <<HELP

  ${B}1  install${N}     add the library to KiCad (safe to run again)
  ${B}2  status${N}      check what is set up
  ${B}3  update${N}      download the latest parts
  ${B}4  uninstall${N}   take the library back out of KiCad
     use 9.0     choose a KiCad version, if you have several
  ${B}h  help${N}        this list
  ${B}q  quit${N}

HELP
}

run() {
    case $1 in
        1|i|install) cmd_install ;;  2|s|status) cmd_status ;;  3|u|update) cmd_update ;;  4|uninstall|remove) cmd_uninstall ;;
        use) cmd_use "${2:-}" ;;     h|help|'?'|-h|--help) cmd_help ;;
        *) fail "I don't know '$1'. Type help for the list."; return 2 ;;
    esac
}

repl() {
    say "${B}tbd-kicad${N}  KiCad symbols, footprints and 3D models"
    cmd_help
    find_kicad && say "Found KiCad ${CFG##*/}. Type ${B}1${N} to install."
    while :; do
        printf '%s' "${B}tbd-kicad>${N} "
        IFS= read -r line || { say; break; }
        set -- $line
        [ $# -eq 0 ] && continue
        case $1 in q|quit|exit) break ;; esac
        run "$@"
    done
    say "Bye."
}

main() {
    case $(uname -s) in MINGW*|MSYS*|CYGWIN*) fail "on Windows, please run install.ps1 in PowerShell."; return 1 ;; esac
    c=''; a=''
    for x in "$@"; do
        case $x in -y|--yes) YES=1 ;; *) if [ -z "$c" ]; then c=$x; else a=$x; fi ;; esac
    done
    if [ -n "$c" ]; then run "$c" "$a"; else repl; fi
}

main "$@"
