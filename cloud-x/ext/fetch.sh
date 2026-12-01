#!/usr/bin/env bash
# Descarga reproducible de los repositorios externos fijados en external.lock (solo lectura, sin credenciales, sin ejecutar sus scripts).
# uso: bash ext/fetch.sh [nombre]
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p vendor
while IFS=$'\t' read -r name url commit lic; do
  [[ -z "${name:-}" || "$name" == \#* ]] && continue
  [[ -n "${1:-}" && "$1" != "$name" ]] && continue
  d="vendor/$name"
  if [[ -d "$d/.git" && "$(git -C "$d" rev-parse HEAD 2>/dev/null)" == "$commit" ]]; then echo "ok  $name @ ${commit:0:10}"; continue; fi
  rm -rf "$d"; mkdir -p "$d"; git -C "$d" init -q; git -C "$d" remote add origin "$url"
  GIT_LFS_SKIP_SMUDGE=1 git -C "$d" fetch -q --depth 1 origin "$commit"; GIT_LFS_SKIP_SMUDGE=1 git -C "$d" checkout -q FETCH_HEAD
  [[ "$(git -C "$d" rev-parse HEAD)" == "$commit" ]] || { echo "commit inesperado en $name"; exit 1; }
  echo "ok  $name @ ${commit:0:10}  ($lic)"
done < external.lock
