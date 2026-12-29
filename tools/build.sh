#!/usr/bin/env bash
# Translate and build one disc with the pinned backend. Everything stays under local/.
# usage: tools/build.sh NAME IMAGE.iso SCANNERS [port.sh options]     SCANNERS: scripts/ of AlexWooz/gt4-staticrecomp at fa4ce44e
# The boot program is plain, so all of it is translated here. Addresses that runs report (games/NAME/entries.txt) are kept from build to build.
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd); name=$1 iso=$(realpath "$2") scanners=$(realpath "$3"); shift 3
backend=${WRC_BACKEND:-$root/local/backend}  # another directory leaves a running build alone
python3 -B "$root/tools/backend.py" "$backend" --downloads "${PS2_DOWNLOADS:-$root/local/downloads}"
program=$(python3 -B "$root/tools/inspect_disc.py" "$backend" "$iso" | python3 -c 'import json,sys; print(json.load(sys.stdin)["program"])')
cd "$backend"
chmod +x scripts/*.sh  # zipfile drops the mode bits
[ -x build/tools/eerecomp ] || PS2_JOBS=${PS2_JOBS:-6} bash scripts/setup.sh --native-only
game=games/$name
mkdir -p "$game/disc"
python3 -I scripts/disc.py extract "$iso" "$game/disc" "$program" > /dev/null
work=$(mktemp -d "$backend/scan-XXXXXX"); trap 'rm -rf "$work"' EXIT
build/tools/eerecomp "$game/disc/$program" --out "$work" | head -1
python3 -B "$root/tools/scan_entries.py" "$scanners" "$game/disc/$program" "$work" "$game/entries.txt"
# Small changes to the program of one exact version, named by serial and checksum (game-patches/); other versions are translated as they are.
crc=$(python3 -I scripts/pnach.py crc "$game/disc/$program")
for file in "$root"/game-patches/*_"$crc".pnach; do [ ! -f "$file" ] || set -- "$@" --pnach "$file"; done
port() { PS2_JOBS=${PS2_JOBS:-6} bash scripts/port.sh "$name" "$iso" --native-only --no-explore "$@"; }
port "$@"
# The first vector unit's programs, once their block is known (tools/vu0.py); a second pass compiles them in.
code=0; python3 -B "$root/tools/vu0.py" "$backend" "$name" "$iso" || code=$?
[ "$code" = 0 ] && exit 0
[ "$code" = 3 ] || exit "$code"
port "$@"
