#!/bin/bash

# Get current track info
title=$(playerctl metadata title)
artist=$(playerctl metadata artist)
status=$(playerctl status)

notify-send -a "Spotify" "🎶 $artist - $title" "Status: $status"
