#!/usr/bin/env python3
"""
Voice Video Generator
Creates minimalist videos with text overlays from audio and transcript
"""

import os
import sys
from pathlib import Path
from typing import List, Tuple
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from moviepy import (
    AudioFileClip,
    VideoClip,
    CompositeVideoClip,
    TextClip,
    ImageClip,
)


def create_gradient_background(width: int, height: int, color1=(20, 20, 30), color2=(40, 40, 50)):
    """Create a subtle gradient background"""
    gradient = np.zeros((height, width, 3), dtype=np.uint8)
    
    for y in range(height):
        ratio = y / height
        r = int(color1[0] * (1 - ratio) + color2[0] * ratio)
        g = int(color1[1] * (1 - ratio) + color2[1] * ratio)
        b = int(color1[2] * (1 - ratio) + color2[2] * ratio)
        gradient[y, :] = [r, g, b]
    
    return gradient


def split_transcript_into_lines(transcript: str) -> List[str]:
    """Split transcript into lines for display"""
    lines = [line.strip() for line in transcript.split('\n') if line.strip()]
    return lines


def calculate_line_timings(lines: List[str], total_duration: float) -> List[Tuple[str, float, float]]:
    """Calculate start and end times for each line based on relative length"""
    total_chars = sum(len(line) for line in lines)
    
    timings = []
    current_time = 0
    
    for line in lines:
        line_duration = (len(line) / total_chars) * total_duration
        timings.append((line, current_time, current_time + line_duration))
        current_time += line_duration
    
    return timings


def create_text_clip(text: str, duration: float, video_size: Tuple[int, int], 
                     fontsize: int = 48, color: str = 'white', 
                     start_time: float = 0) -> TextClip:
    """Create a text clip with specified parameters"""
    try:
        txt_clip = TextClip(
            text=text,
            font_size=fontsize,
            color=color,
            font='Arial',
            size=(video_size[0] - 200, None),
            method='caption',
            text_align='center'
        )
        txt_clip = txt_clip.with_position('center').with_duration(duration).with_start(start_time)
        return txt_clip
    except Exception as e:
        print(f"Error creating text clip: {e}")
        print("Attempting with default font...")
        txt_clip = TextClip(
            text=text,
            font_size=fontsize,
            color=color,
            size=(video_size[0] - 200, None),
            method='caption',
            text_align='center'
        )
        txt_clip = txt_clip.with_position('center').with_duration(duration).with_start(start_time)
        return txt_clip


def generate_video(audio_path: str, transcript: str, output_path: str, 
                   video_size: Tuple[int, int] = (1920, 1080),
                   style: str = 'gradient'):
    """
    Generate video from audio and transcript
    
    Args:
        audio_path: Path to audio file (WAV, MP3, etc.)
        transcript: Full text transcript
        output_path: Path for output video file
        video_size: Video dimensions (width, height)
        style: Visual style ('gradient', 'solid', 'geometric')
    """
    print(f"Loading audio from {audio_path}...")
    audio = AudioFileClip(audio_path)
    duration = audio.duration
    
    print(f"Audio duration: {duration:.2f} seconds")
    
    print("Creating background...")
    if style == 'gradient':
        background_array = create_gradient_background(video_size[0], video_size[1])
    elif style == 'solid':
        background_array = np.full((video_size[1], video_size[0], 3), [25, 25, 35], dtype=np.uint8)
    else:
        background_array = create_gradient_background(video_size[0], video_size[1])
    
    background = ImageClip(background_array).with_duration(duration)
    
    print("Processing transcript...")
    lines = split_transcript_into_lines(transcript)
    print(f"Split into {len(lines)} lines")
    
    print("Calculating timings...")
    line_timings = calculate_line_timings(lines, duration)
    
    print("Creating text overlays...")
    text_clips = []
    for i, (line, start, end) in enumerate(line_timings):
        print(f"  Line {i+1}/{len(lines)}: '{line[:40]}...' ({start:.1f}s - {end:.1f}s)")
        txt_clip = create_text_clip(
            line,
            duration=end - start,
            video_size=video_size,
            fontsize=52,
            color='white',
            start_time=start
        )
        text_clips.append(txt_clip)
    
    print("Compositing video...")
    video = CompositeVideoClip([background] + text_clips)
    video = video.with_audio(audio)
    
    print(f"Writing video to {output_path}...")
    video.write_videofile(
        output_path,
        fps=24,
        codec='libx264',
        audio_codec='aac',
        temp_audiofile='temp-audio.m4a',
        remove_temp=True,
        preset='medium'
    )
    
    print(f"✓ Video generated successfully: {output_path}")
    
    audio.close()
    video.close()


def main():
    if len(sys.argv) < 4:
        print("Usage: python generate_video.py <audio_file> <transcript_file> <output_file> [style]")
        print("\nStyles: gradient (default), solid, geometric")
        print("\nExample:")
        print("  python generate_video.py audio.wav transcript.txt output.mp4 gradient")
        sys.exit(1)
    
    audio_path = sys.argv[1]
    transcript_path = sys.argv[2]
    output_path = sys.argv[3]
    style = sys.argv[4] if len(sys.argv) > 4 else 'gradient'
    
    if not os.path.exists(audio_path):
        print(f"Error: Audio file not found: {audio_path}")
        sys.exit(1)
    
    if not os.path.exists(transcript_path):
        print(f"Error: Transcript file not found: {transcript_path}")
        sys.exit(1)
    
    with open(transcript_path, 'r') as f:
        transcript = f.read()
    
    generate_video(audio_path, transcript, output_path, style=style)


if __name__ == "__main__":
    main()
