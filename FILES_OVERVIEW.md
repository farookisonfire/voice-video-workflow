# Voice Video Workflow - Files Overview

## Core Tools

### 1. generate_video.py
**Purpose**: Main video generation script  
**What it does**: Takes audio + transcript → creates video with text overlays  
**How to use**:
```bash
python3 generate_video.py audio.wav transcript.txt output.mp4 [style]
```

### 2. extract_clip.py
**Purpose**: Extract clips from full videos for social media  
**What it does**: Cuts segments and optionally resizes for different platforms  
**How to use**:
```bash
python3 extract_clip.py piece_001.mp4 0:15 0:45 clip.mp4 instagram
```
**Platform options**: `instagram` (1:1), `tiktok`/`reels` (9:16), `twitter`/`x` (16:9)

### 3. create_video.sh
**Purpose**: Wrapper script for easier video generation  
**What it does**: Simple interface to generate_video.py  
**How to use**:
```bash
./create_video.sh audio.wav transcript.txt output.mp4
```

## Documentation Files

### README.md
- Complete technical documentation
- All features and options explained
- Troubleshooting guide
- Technical specifications

### QUICK_START.md
- Step-by-step first video guide
- Practical examples
- Immediate next steps

### WORKFLOW_SUMMARY.md
- High-level overview of the entire system
- Integration with your creative process
- Future enhancement ideas

### FILES_OVERVIEW.md (this file)
- Quick reference for all files
- What each tool does
- How to use them

## Example Files

### example_transcript.txt
Your first piece transcript:
```
are you aware that you are moving through life on an invisible track?
as long as you remain on the track, your decisions are not fully your own
...
```

### test_output.mp4
Test video generated during setup - proof the system works!

## Quick Reference Commands

### Generate a Video
```bash
# Full control
python3 generate_video.py piece_001.wav piece_001_transcript.txt piece_001.mp4 gradient

# Simple way
./create_video.sh piece_001.wav piece_001_transcript.txt piece_001.mp4
```

### Extract a Social Media Clip
```bash
# Instagram square (1:1)
python3 extract_clip.py piece_001.mp4 0:30 1:00 instagram_clip.mp4 instagram

# TikTok/Reels vertical (9:16)
python3 extract_clip.py piece_001.mp4 1:15 1:45 tiktok_clip.mp4 tiktok

# Twitter (smaller 16:9)
python3 extract_clip.py piece_001.mp4 2:00 2:30 twitter_clip.mp4 twitter
```

## Typical Workflow

1. **Create**
   - Record audio (WAV)
   - Write transcript (TXT)

2. **Generate**
   - Run: `./create_video.sh audio.wav transcript.txt output.mp4`

3. **Review**
   - Watch the video
   - Adjust transcript if timing is off
   - Re-generate if needed

4. **Distribute**
   - Upload full piece to YouTube
   - Extract clips: `python3 extract_clip.py ...`
   - Share clips on social platforms

## File Organization (Suggested)

```
~/voice-work/
├── pieces/
│   ├── piece_001/
│   │   ├── audio.wav
│   │   ├── transcript.txt
│   │   └── full.mp4
│   ├── piece_002/
│   │   ├── audio.wav
│   │   ├── transcript.txt
│   │   └── full.mp4
│   └── ...
├── clips/
│   ├── piece_001_instagram.mp4
│   ├── piece_001_tiktok.mp4
│   └── ...
└── voice-video-workflow/  (this tool directory)
    ├── generate_video.py
    ├── extract_clip.py
    ├── create_video.sh
    └── ...
```

## What Each File Does - At a Glance

| File | Type | Purpose |
|------|------|---------|
| generate_video.py | Script | Creates videos from audio + text |
| extract_clip.py | Script | Extracts clips for social media |
| create_video.sh | Wrapper | Simplifies video generation |
| README.md | Docs | Complete documentation |
| QUICK_START.md | Docs | Getting started guide |
| WORKFLOW_SUMMARY.md | Docs | Big picture overview |
| FILES_OVERVIEW.md | Docs | This quick reference |
| example_transcript.txt | Data | Your first piece text |
| test_output.mp4 | Example | Proof it works |

## Where to Start

1. **New to this?** → Read `QUICK_START.md`
2. **Ready to generate?** → Use `create_video.sh`
3. **Need details?** → Check `README.md`
4. **Want big picture?** → See `WORKFLOW_SUMMARY.md`
5. **Quick lookup?** → Use this file

## Getting Help

Each script has built-in help:

```bash
# Video generation help
python3 generate_video.py

# Clip extraction help
python3 extract_clip.py

# Wrapper help
./create_video.sh
```

## Everything You Need

✅ Video generation → `generate_video.py`  
✅ Social clips → `extract_clip.py`  
✅ Easy interface → `create_video.sh`  
✅ Full docs → `README.md`  
✅ Quick start → `QUICK_START.md`  
✅ Overview → `WORKFLOW_SUMMARY.md`  
✅ This reference → `FILES_OVERVIEW.md`

**You're equipped to start creating.**
