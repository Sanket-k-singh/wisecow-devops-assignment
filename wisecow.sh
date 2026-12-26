#!/usr/bin/env bash

SRVPORT=4499

prerequisites() {
    command -v cowsay >/dev/null 2>&1 &&
    command -v fortune >/dev/null 2>&1 &&
    command -v nc >/dev/null 2>&1 || exit 1
}

main() {
    prerequisites
    echo "Wisdom served on port=$SRVPORT..."

    while true; do
        mod="$(fortune | cowsay)"

        {
            printf 'HTTP/1.1 200 OK\r\n'
            printf 'Content-Type: text/html; charset=utf-8\r\n'
            printf 'Connection: close\r\n'
            printf '\r\n'
            printf '<html><body><pre>\n'
            printf '%s\n' "$mod"
            printf '</pre></body></html>\n'
        } | nc -l -p "$SRVPORT" -q 1
    done
}

main