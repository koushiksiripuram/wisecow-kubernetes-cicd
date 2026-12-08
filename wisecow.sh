#!/usr/bin/env bash

SRVPORT=4499

handle_request() {
    read -r request

    mod=$(fortune)

    printf 'HTTP/1.1 200 OK\r\n'
    printf 'Content-Type: text/html; charset=utf-8\r\n'
    printf 'Connection: close\r\n\r\n'

    printf '<pre>'
    cowsay "$mod"
    printf '</pre>'
}

prerequisites() {
    command -v socat >/dev/null 2>&1 &&
    command -v fortune >/dev/null 2>&1 &&
    command -v cowsay >/dev/null 2>&1 || {
        echo "Install prerequisites."
        exit 1
    }
}

main() {
    prerequisites
    echo "Wisecow serving on port=$SRVPORT..."

    socat TCP-LISTEN:$SRVPORT,reuseaddr,fork EXEC:"$PWD/wisecow.sh handle"
}

if [ "$1" = "handle" ]; then
    handle_request
else
    main
fi
