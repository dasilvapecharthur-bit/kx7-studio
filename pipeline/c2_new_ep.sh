#!/bin/bash
# Compte 2 — prepare a new episode work dir from the ep1 template.
# usage: bash c2_new_ep.sh NN   -> /home/claude/c2eNN
set -e
N=$1; [ -z "$N" ] && { echo "usage: c2_new_ep.sh NN"; exit 1; }
R=/home/claude/kx7-studio; E=/home/claude/c2e$N; T=$R/eps/c2_ep01_youtube
mkdir -p $E/plates $E/out
cp $R/eps/ep11_full/* $E/
cp $T/*.py $T/*.sh $T/SETS_API.md $E/
cp $T/city.png $E/plates/city.png; cp $T/city2.png $E/plates/city2.png
cp $R/assets/c2_music.mp3 $E/music.mp3
cd $E && sed -i "s#/home/claude/c2e[0-9][0-9]*\\b#$E#g; s#/home/claude/ep11\\b#$E#g" *.py *.sh
rm -f $E/timing.json $E/title_words.json
echo "READY $E"
