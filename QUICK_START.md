# Quick Start Guide

## Generate Your First Video

You have everything you need! Here's how to create your first video:

### Step 1: Prepare Your Files

You already have:
- ✅ Audio recording (WAV format)
- ✅ Transcript text

Save your transcript to a file:
```bash
# Save your transcript text to a file called "piece_001_transcript.txt"
# (Use any text editor or run this command)
cat > piece_001_transcript.txt << 'EOF'
are you aware that you are moving through life on an invisible track?
as long as you remain on the track, your decisions are not fully your own
you have some choice, the track forks and you can decide which fork to go down
but as long as you are unaware that the track exists, your choices will be limited
as a young child you are most free during play, when your imagination is unconstrained
when school begins, the tracks, which represent the foundation of your conditioning, are laid
the tracks are strengthened through years of routine, competition, and socialization
one year flows predictably into the next
one authority figure is exchanged for another
time passes, life happens, you react
this cycle continues, and leaves most of life's possibilities unexplored
this is the tragedy we realize when our time is up
EOF
```

### Step 2: Run the Generator

```bash
# Navigate to the workflow directory
cd /home/ubuntu/voice-video-workflow

# Generate your video
python3 generate_video.py /path/to/your/audio.wav piece_001_transcript.txt piece_001.mp4 gradient
```

Replace `/path/to/your/audio.wav` with the actual path to your WAV file.

### Step 3: Check Your Video

```bash
# Verify the video was created
ls -lh piece_001.mp4
```

Your video is ready! It's in MP4 format, ready for upload to YouTube or any platform.

## What Happens Next

The script will:
1. Load your audio (shows duration)
2. Create a minimal gradient background
3. Split your transcript into 12 lines
4. Calculate timing for each line based on length
5. Render text overlays
6. Combine everything
7. Export the final MP4

This takes about 10-30 seconds depending on audio length.

## Example Output

```
Loading audio from audio.wav...
Audio duration: 95.23 seconds
Creating background...
Processing transcript...
Split into 12 lines
Calculating timings...
Creating text overlays...
  Line 1/12: 'are you aware that you are moving throug...' (0.0s - 6.2s)
  Line 2/12: 'as long as you remain on the track, your...' (6.2s - 12.8s)
  ...
Compositing video...
Writing video to piece_001.mp4...
✓ Video generated successfully: piece_001.mp4
```

## Adjusting Timing

If the text timing doesn't feel right:

1. **Text moves too fast**: Combine some lines in your transcript (fewer line breaks)
2. **Text moves too slow**: Split long lines into shorter ones (more line breaks)
3. **Text doesn't match speech**: Reorganize line breaks to match your natural pauses

The timing is proportional to line length, so a line with 100 characters gets twice as much time as a line with 50 characters.

## Different Visual Styles

Try different backgrounds:

```bash
# Subtle gradient (default)
python3 generate_video.py audio.wav transcript.txt output.mp4 gradient

# Solid dark background
python3 generate_video.py audio.wav transcript.txt output.mp4 solid
```

## Creating Multiple Pieces

Develop a naming convention:

```bash
piece_001.wav → piece_001_transcript.txt → piece_001.mp4
piece_002.wav → piece_002_transcript.txt → piece_002.mp4
```

This keeps everything organized as you build your archive.

## What's Next

After your first successful video:
1. ✅ Review the pacing - does text timing match your voice?
2. ✅ Adjust transcript line breaks if needed
3. ✅ Re-run the script with adjustments
4. ✅ Upload to YouTube or your chosen platform
5. ✅ Extract clips for social media

You now have a repeatable workflow for all future pieces!
