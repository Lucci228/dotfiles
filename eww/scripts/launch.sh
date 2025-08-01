#!/bin/bash

# IDK why eww doesn't allow launching programs directly
# Even launch.sh $1 doesn't work, whyyyyy?

declare target

case $1 in
    --taskmanager) 	target="kitty --start-as=fullscreen /usr/bin/btop" ;;
	--filemanager) 	target="thunar" ;;
	--webbrowser) 	target="firefox" ;;
	--terminal) 	target="kitty" ;;
	--texteditor) 	target="subl" ;;
	--calendar)		target="gnome-calendar"
esac

$target &
eww close-all