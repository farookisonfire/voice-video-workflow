#!/bin/bash

if [ "$#" -lt 3 ]; then
    echo "Usage: ./create_video.sh <audio_file> <transcript_file> <output_file> [style]"
    echo ""
    echo "Styles: gradient (default), solid"
    echo ""
    echo "Example:"
    echo "  ./create_video.sh piece_001.wav piece_001_transcript.txt piece_001.mp4 gradient"
    exit 1
fi

AUDIO_FILE="$1"
TRANSCRIPT_FILE="$2"
OUTPUT_FILE="$3"
STYLE="${4:-gradient}"  # Default to gradient if not specified

if [ ! -f "$AUDIO_FILE" ]; then
    echo "Error: Audio file not found: $AUDIO_FILE"
    exit 1
fi

if [ ! -f "$TRANSCRIPT_FILE" ]; then
    echo "Error: Transcript file not found: $TRANSCRIPT_FILE"
    exit 1
fi

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

echo "Generating video..."
echo "  Audio: $AUDIO_FILE"
echo "  Transcript: $TRANSCRIPT_FILE"
echo "  Output: $OUTPUT_FILE"
echo "  Style: $STYLE"
echo ""

python3 "$SCRIPT_DIR/generate_video.py" "$AUDIO_FILE" "$TRANSCRIPT_FILE" "$OUTPUT_FILE" "$STYLE"

if [ $? -eq 0 ]; then
    echo ""
    echo "✓ Success! Video saved to: $OUTPUT_FILE"
    
    if [ -f "$OUTPUT_FILE" ]; then
        SIZE=$(du -h "$OUTPUT_FILE" | cut -f1)
        echo "  File size: $SIZE"
    fi
else
    echo ""
    echo "✗ Error: Video generation failed"
    exit 1
fi
