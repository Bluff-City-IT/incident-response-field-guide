#!/bin/bash
# Bash on GNU/Linux. Ordinary account. Only use a stable local copy in a trusted directory.
# See toolkit/README.md for effects, privileges, output and failure handling.
set -eu
umask 077
export LC_ALL=C
PATH=/usr/bin:/bin
export PATH
utc() { date -u '+%Y-%m-%dT%H:%M:%SZ'; }
fail() { printf '%s\tFAILED\t%s\n' "$(utc)" "$1" >&2; exit 1; }
trap 'fail interrupted' HUP INT TERM
[[ $# == 3 ]] || fail 'expected ID absolute-input absolute-new-record'
id=$1
src=$2
out=$3
[[ $id =~ ^[A-Za-z0-9][A-Za-z0-9_-]{0,47}$ ]] || fail 'invalid evidence ID'
[[ $src == /* && $out == /* ]] || fail 'use absolute paths'
[[ -f $src && ! -L $src && -r $src ]] || fail 'input must be a readable regular copy'
[[ ! -e $out && ! -L $out ]] || fail 'record exists'
set -C
exec 3>"$out" || fail 'cannot create record'
started=$(utc)
printf '%s\tSTART\t%s\n' "$started" "$id" >&3 || fail 'record write'
abort_record() {
    printf '%s\tFAILED\t%s\n' "$(utc)" "$1" >&3 || true
    fail "$1"
}
metadata() { stat -c '%d:%i:%s:%y:%z' -- "$src"; }
before=$(metadata) || abort_record 'input metadata unavailable'
bytes=$(stat -c '%s' -- "$src") || abort_record 'size unavailable'
result=$(sha256sum < "$src") || abort_record 'read failed'
hex=${result%% *}
[[ $hex =~ ^[a-f0-9]{64}$ ]] || abort_record 'invalid digest'
after=$(metadata) || abort_record 'input disappeared'
[[ $after == "$before" ]] || abort_record 'copy changed'
printf '%s\tOK\t%s\t%s\tSHA256\t%s\n' "$(utc)" "$id" "$bytes" "$hex" >&3 || fail 'final write'
exec 3>&-
