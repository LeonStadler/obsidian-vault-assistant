#!/bin/sh
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
if [ -f "$root/runtime/bin/node" ]; then
  if [ ! -x "$root/runtime/bin/node" ]; then chmod u+x "$root/runtime/bin/node"; fi
  exec "$root/runtime/bin/node" "$root/hooks/documentation.mjs" "$@"
fi
exec node "$root/hooks/documentation.mjs" "$@"
