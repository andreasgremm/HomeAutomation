#!/bin/bash
#
# Anpassung der Datumsangabe auf Basis der Bildinformation
#
# Parameter 1: Dateiname
#

re='Zeitstempel.+Bildes:[[:blank:]]?([0-9]{4}):([0-9]{2}):([0-9]{2})[[:blank:]]?([0-9]{2}):([0-9]{2}):([0-9]{2})$'

zeitstempelzeile=$(exiv2 "$1" | grep "Zeitstempel")
echo "$1" - "$zeitstempelzeile"

if [[ "$zeitstempelzeile" =~ $re ]]
then
    touch -m -a -t ${BASH_REMATCH[1]}${BASH_REMATCH[2]}${BASH_REMATCH[3]}${BASH_REMATCH[4]}${BASH_REMATCH[5]}.${BASH_REMATCH[6]} "$1"
fi
