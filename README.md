# Voice Video Workflow

A minimalist video generation tool that creates videos with text overlays from audio recordings and transcripts. Designed for philosophical voice recordings with clean, distraction-free visuals.

## Features

- **Automatic text timing**: Intelligently distributes text lines across your audio duration based on line length
- **Minimal aesthetics**: Subtle gradient or solid backgrounds that don't compete with your message
- **Clean typography**: Large, readable text overlays centered on screen
- **Simple workflow**: Audio file + transcript text → finished video

## Installation

### Prerequisites

- Python 3.12 or higher
- pip (Python package manager)

### Setup

1. Install required packages:
```bash
pip3 install moviepy pillow numpy scipy
```

2. The script is ready to use!

## Usage

### Basic Command

```bash
python3 generate_video.py <audio_file> <transcript_file> <output_file> [style]
```

### Parameters

- `audio_file`: Path to your audio file (WAV, MP3, etc.)
- `transcript_file`: Path to text file containing your transcript
- `output_file`: Path where the output video should be saved (MP4)
- `style` (optional): Visual style - `gradient` (default), `solid`, or `geometric`

### Example

```bash
python3 generate_video.py my_piece.wav transcript.txt output.mp4 gradient
```

## Transcript Format

Your transcript file should contain your text with each major line on a new line. The script will:
- Split lines based on newlines
- Calculate timing based on relative length of each line
- Display each line at the appropriate time during the video

Example transcript format:
```
are you aware that you are moving through life on an invisible track?
as long as you remain on the track, your decisions are not fully your own
you have some choice, the track forks and you can decide which fork to go down
```

## Visual Styles

### Gradient (default)
Subtle dark gradient background (dark blue-grey tones)

### Solid
Single solid dark color background

### Geometric
(Future: abstract geometric patterns)

## Output

- **Video format**: MP4 (H.264)
- **Resolution**: 1920x1080 (Full HD)
- **Frame rate**: 24 fps
- **Audio codec**: AAC
- **Text style**: White text, large font (52pt), centered
- **Text area**: Full width minus 200px margins for readability

## How It Works

1. **Load audio**: Reads your audio file and determines duration
2. **Create background**: Generates minimal visual background
3. **Process transcript**: Splits your text into display lines
4. **Calculate timing**: Distributes lines across the audio duration proportionally
5. **Render text**: Creates text overlays with proper timing
6. **Composite**: Combines background, text, and audio
7. **Export**: Writes final MP4 file

## Tips for Best Results

### Audio Quality
- Use WAV format for best quality (the format you're already using)
- Ensure good recording levels (not too quiet or clipping)
- Record in a quiet space to minimize background noise

### Transcript Formatting
- Break lines where you want visual separation
- Each line should be a complete thought
- Shorter lines will display for less time, longer lines for more time
- Keep lines readable (not too long for screen display)

### Font Considerations
- The script tries to use Arial font
- If Arial is not available, it falls back to the system default font
- Text is automatically wrapped to fit screen width (with margins)

## Workflow Integration

### For Your Full Pieces

1. **Record your audio** (you're already doing this with your WAV setup)
2. **Save your transcript** as a .txt file
3. **Run the script**:
   ```bash
   python3 generate_video.py piece_001.wav piece_001_transcript.txt piece_001.mp4 gradient
   ```
4. **Output is ready** for upload to YouTube or other platforms

### For Creating Social Media Clips

After generating your full video, you can:
1. Use video editing software (like iMovie, DaVinci Resolve, or online tools) to extract specific segments
2. Resize for different platforms (1:1 for Instagram, 9:16 for TikTok/Reels, etc.)
3. The text overlay will remain readable when resizing

## File Structure

```
voice-video-workflow/
├── generate_video.py        # Main script
├── README.md                # This file
├── example_transcript.txt   # Your first piece transcript
└── [your files]             # Your audio and output files
```

## Troubleshooting

### "Invalid font Arial" warning
- This is normal and handled automatically
- The script falls back to system default font
- Your video will still generate correctly

### Video appears too fast/slow
- Check that your transcript line breaks match your speaking rhythm
- Adjust transcript formatting: more lines = faster text changes

### Audio sync issues
- Ensure your audio file isn't corrupted
- Try re-encoding your WAV file if needed
- Check that audio duration matches expectations

## Next Steps

Once you have your first video:
1. Review the timing and adjust transcript line breaks if needed
2. Experiment with different visual styles
3. Develop your rhythm for creating pieces regularly
4. Build up your archive of pieces

## Technical Details

- Built with MoviePy (video editing)
- Uses NumPy for background generation
- Pillow (PIL) for image manipulation
- Scipy for audio handling (test files)

## Future Enhancements

Potential additions based on your needs:
- More visual styles (abstract patterns, slow-moving gradients)
- Custom font selection
- Fade in/out effects for text
- Background music/ambiance layer
- Batch processing for multiple pieces
- Automated clip extraction for social media

---

*Created for anonymous philosophical voice recordings*
