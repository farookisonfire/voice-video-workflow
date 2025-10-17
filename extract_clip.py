#!/usr/bin/env python3
"""
Extract Clip Tool
Extracts a segment from your full video for social media use
"""

import os
import sys
from moviepy import VideoFileClip


def extract_clip(input_video: str, output_video: str, start_time: float, end_time: float, 
                 resize_for: str = None):
    """
    Extract a clip from a video file
    
    Args:
        input_video: Path to source video
        output_video: Path for output clip
        start_time: Start time in seconds
        end_time: End time in seconds
        resize_for: Platform to resize for ('instagram', 'tiktok', 'twitter', or None for original)
    """
    print(f"Loading video from {input_video}...")
    video = VideoFileClip(input_video)
    
    print(f"Original video duration: {video.duration:.2f} seconds")
    print(f"Extracting clip from {start_time}s to {end_time}s...")
    
    clip = video.subclipped(start_time, end_time)
    
    if resize_for:
        original_size = clip.size
        print(f"Original size: {original_size[0]}x{original_size[1]}")
        
        if resize_for == 'instagram':
            size = min(original_size)
            clip = clip.cropped(x_center=original_size[0]/2, y_center=original_size[1]/2, 
                              width=size, height=size)
            print(f"Resized for Instagram: {size}x{size} (1:1)")
            
        elif resize_for == 'tiktok' or resize_for == 'reels':
            width = original_size[0]
            height = int(width * 16 / 9)
            if height > original_size[1]:
                height = original_size[1]
                width = int(height * 9 / 16)
            clip = clip.cropped(x_center=original_size[0]/2, y_center=original_size[1]/2,
                              width=width, height=height)
            print(f"Resized for TikTok/Reels: {width}x{height} (9:16)")
            
        elif resize_for == 'twitter' or resize_for == 'x':
            clip = clip.resized(width=1280)
            print(f"Resized for Twitter/X: 1280x720 (16:9)")
    
    print(f"Writing clip to {output_video}...")
    clip.write_videofile(
        output_video,
        codec='libx264',
        audio_codec='aac',
        temp_audiofile='temp-audio.m4a',
        remove_temp=True,
        preset='medium'
    )
    
    print(f"✓ Clip extracted successfully: {output_video}")
    print(f"  Duration: {clip.duration:.2f} seconds")
    print(f"  Size: {clip.size[0]}x{clip.size[1]}")
    
    video.close()
    clip.close()


def parse_time(time_str: str) -> float:
    """Convert time string (MM:SS or SS) to seconds"""
    if ':' in time_str:
        parts = time_str.split(':')
        if len(parts) == 2:
            minutes, seconds = parts
            return int(minutes) * 60 + float(seconds)
        elif len(parts) == 3:
            hours, minutes, seconds = parts
            return int(hours) * 3600 + int(minutes) * 60 + float(seconds)
    return float(time_str)


def main():
    if len(sys.argv) < 5:
        print("Usage: python extract_clip.py <input_video> <start_time> <end_time> <output_video> [platform]")
        print("\nTime format: MM:SS or SS (seconds)")
        print("Platforms: instagram, tiktok, reels, twitter, x (or none for original size)")
        print("\nExamples:")
        print("  python extract_clip.py piece_001.mp4 0:15 0:45 clip_001.mp4")
        print("  python extract_clip.py piece_001.mp4 15 45 clip_001.mp4 instagram")
        print("  python extract_clip.py piece_001.mp4 1:30 2:00 clip_001.mp4 tiktok")
        sys.exit(1)
    
    input_video = sys.argv[1]
    start_time = parse_time(sys.argv[2])
    end_time = parse_time(sys.argv[3])
    output_video = sys.argv[4]
    platform = sys.argv[5].lower() if len(sys.argv) > 5 else None
    
    if not os.path.exists(input_video):
        print(f"Error: Input video not found: {input_video}")
        sys.exit(1)
    
    if start_time >= end_time:
        print(f"Error: Start time ({start_time}s) must be before end time ({end_time}s)")
        sys.exit(1)
    
    extract_clip(input_video, output_video, start_time, end_time, platform)


if __name__ == "__main__":
    main()
