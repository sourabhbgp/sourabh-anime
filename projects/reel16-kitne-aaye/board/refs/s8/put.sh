#!/bin/sh
# put.sh <slot>: S8 sheet to its Studio slot (tmp + rename)
cp "$1.png" "../../frames/.$1.tmp.png" && mv "../../frames/.$1.tmp.png" "../../frames/$1.png"
