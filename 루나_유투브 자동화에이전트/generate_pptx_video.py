import os
from gtts import gTTS
from moviepy import ImageClip, AudioFileClip, TextClip, CompositeVideoClip, concatenate_videoclips
import moviepy.config as config

# moviepy 2.2 uses a different approach for ImageMagick, usually auto-detected on Windows if installed.
# If ImageMagick is not installed, TextClip will fail.
# For this script, we assume the user has ImageMagick installed or we will handle the error gracefully.

from PIL import Image, ImageDraw, ImageFont
import numpy as np

def create_scene(bg_image_path, text, spoken_text, duration_padding=0.5):
    """Creates a single video scene (slide) with background, audio, and animated text."""
    temp_audio = f"temp_{abs(hash(spoken_text))}.mp3"
    temp_img = f"temp_frame_{abs(hash(spoken_text))}.png"
    
    # 1. Generate Audio
    tts = gTTS(text=spoken_text, lang='ko')
    tts.save(temp_audio)
    
    audio_clip = AudioFileClip(temp_audio)
    scene_duration = audio_clip.duration + duration_padding
    
    # 2. Setup Background & Text using Pillow
    font_path = r"C:\Windows\Fonts\malgun.ttf"
    
    try:
        # Load image, resize and darken
        base_img = Image.open(bg_image_path).convert("RGBA")
        # Resize to a standard height like 1080
        aspect_ratio = base_img.width / base_img.height
        new_width = int(1080 * aspect_ratio)
        base_img = base_img.resize((new_width, 1080), Image.Resampling.LANCZOS)
        
        # Create dark overlay
        overlay = Image.new('RGBA', base_img.size, (0, 0, 0, 128))
        img = Image.alpha_composite(base_img, overlay)
        
        # Draw Text
        draw = ImageDraw.Draw(img)
        font = ImageFont.truetype(font_path, 60)
        
        # Calculate text bounding box for centering
        # Pillow doesn't do multiline easily with textbbox, need to handle lines
        lines = text.split('\n')
        y_text = 1080 / 3 # Start drawing a third of the way down
        
        for line in lines:
            line_bbox = draw.textbbox((0, 0), line, font=font)
            line_width = line_bbox[2] - line_bbox[0]
            line_height = line_bbox[3] - line_bbox[1]
            x_text = (new_width - line_width) / 2
            
            # Simple soft drop shadow
            draw.text((x_text+2, y_text+2), line, font=font, fill=(0,0,0,180))
            draw.text((x_text, y_text), line, font=font, fill=(255,255,255,255))
            y_text += line_height + 15
            
        # Convert back to RGB for moviepy compatibility and save temp frame
        img.convert("RGB").save(temp_img)
        
        # Load into Moviepy
        video_clip = ImageClip(temp_img).with_duration(scene_duration).with_audio(audio_clip)

    except Exception as e:
        print(f"Pillow rendering failed: {e}")
        # absolute fallback
        video_clip = ImageClip(bg_image_path).with_duration(scene_duration).with_audio(audio_clip)

    return video_clip, temp_audio, temp_img

def build_presentation(scenes, bg_image_path, output_filename):
    print("Building PPTX-style animated video...")
    clips = []
    temp_files = []
    
    for i, scene in enumerate(scenes):
        print(f"Processing Scene {i+1}/{len(scenes)}...")
        clip, temp_audio, temp_img = create_scene(bg_image_path, scene['visual_text'], scene['spoken_text'])
        clips.append(clip)
        temp_files.extend([temp_audio, temp_img])
        
    print("Concatenating scenes...")
    # Concatenate all scenes into one continuous video
    final_video = concatenate_videoclips(clips, method="compose")
    
    print(f"Writing final video to {output_filename}...")
    final_video.write_videofile(
        output_filename, 
        fps=24, 
        codec="libx264", 
        audio_codec="aac",
        logger=None # Suppress noisy output
    )
    
    print("Cleaning up temporary clips...")
    final_video.close()
    for c in clips:
        c.close()
        
    print("Cleaning up temporary audio files...")
    for f in temp_files:
        if os.path.exists(f):
            try:
                os.remove(f)
            except Exception as e:
                print(f"Cleanup warning for {f}: {e}")
                
    print("🎉 PPTX-style video generation complete!")


if __name__ == "__main__":
    # Example script for the Spine Surgery channel
    sample_script = [
        {
            "visual_text": "[남양주백병원 척추센터]\n척추 수술 후 통증 증후군(FBSS)\n정확히 알아봅시다",
            "spoken_text": "안녕하십니까, 남양주백병원 척추센터 병원장입니다. 오늘은 많은 분들이 두려워하시는 척추 수술 후 통증 증후군, 즉 FBSS에 대해 명확한 임상 데이터를 기반으로 설명해 드리겠습니다."
        },
        {
            "visual_text": "FBSS의 주요 원인:\n1. 불완전한 감압\n2. 수술 부위의 유착\n3. 척추의 불안정성",
            "spoken_text": "FBSS의 원인은 매우 다양합니다. 대표적으로 신경 주변의 불완전한 감압, 수술 부위 조직의 유착, 그리고 척추 구조 자체의 불안정성이 꼽힙니다. 이는 수술의 실패가 아니라 수술 후 자연스럽게 발생할 수 있는 복합적인 증상입니다."
        },
        {
            "visual_text": "두려워하지 마세요.\n정확한 진단과 \n체계적인 재활이 핵심입니다.",
            "spoken_text": "따라서 수술 후 통증이 재발했다고 해서 두려워하실 필요는 없습니다. 정확한 원인 진단과 체계적인 재활 치료를 병행한다면 충분히 극복할 수 있습니다. 남양주백병원 척추센터가 함께하겠습니다."
        }
    ]
    
    bg_image = r"C:\Users\sunjo\OneDrive\사진\프로필 사진\Generated Image March 26, 2025 - 10_55PM.jpeg"
    
    # Run the builder
    build_presentation(sample_script, bg_image, "fbss_pptx_v2.mp4")
