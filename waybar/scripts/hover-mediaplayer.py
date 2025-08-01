#!/usr/bin/env python3

import json
import subprocess
import sys

def get_player_status():
    try:
        # Get player status
        status = subprocess.check_output(['playerctl', 'status'], 
                                       stderr=subprocess.DEVNULL).decode('utf-8').strip()
        
        # Get metadata
        artist = subprocess.check_output(['playerctl', 'metadata', 'artist'], 
                                       stderr=subprocess.DEVNULL).decode('utf-8').strip()
        title = subprocess.check_output(['playerctl', 'metadata', 'title'], 
                                      stderr=subprocess.DEVNULL).decode('utf-8').strip()
        
        # Format the full text for tooltip/hover
        if artist and title:
            full_text = f"{artist} - {title}"
        elif title:
            full_text = title
        else:
            full_text = "No media"
        
        # Choose minimal indicator based on status
        if status == "Playing":
            indicator = "▶"
        elif status == "Paused":
            indicator = "⏸"
        else:
            indicator = "⏹"
        
        # Create output - show only indicator normally, full text on hover via CSS
        output = {
            "text": indicator,
            "alt": full_text,  # Alternative text for CSS content switching
            "tooltip": f"{full_text}\nStatus: {status}\n\nControls:\nLeft click: Play/Pause\nRight click: Next\nMiddle click: Previous\nScroll: Volume",
            "class": status.lower()
        }
        
        print(json.dumps(output))
        
    except subprocess.CalledProcessError:
        # No player or media found
        output = {
            "text": "",
            "alt": "No media",
            "tooltip": "No media playing",
            "class": "stopped"
        }
        print(json.dumps(output))
    except Exception as e:
        sys.exit(1)

if __name__ == "__main__":
    get_player_status()
