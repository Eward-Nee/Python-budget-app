#! /usr/bin/env nix-shell
#! nix-shell -i bash -p bash

/run/current-system/sw/bin/python "./app.py" > STDOUT.txt 2> STDERR.txt < STDIN.txt