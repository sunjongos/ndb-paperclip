import os
from gtts import gTTS
from moviepy import ImageClip, AudioFileClip

def text_to_speech(text, output_audio_path):
    print(f"Generating TTS audio to {output_audio_path}...")
    tts = gTTS(text=text, lang='ko')
    tts.save(output_audio_path)
    print("Audio generation complete.")

def create_video_from_image_and_audio(image_path, audio_path, output_video_path):
    print(f"Creating video {output_video_path} from {image_path} and {audio_path}...")
    
    # Load the audio file to get its duration
    audio_clip = AudioFileClip(audio_path)
    audio_duration = audio_clip.duration
    
    # Load the static image and set its duration to match the audio
    image_clip = ImageClip(image_path).with_duration(audio_duration)
    
    # Set the audio of the image clip
    video_clip = image_clip.with_audio(audio_clip)
    
    # Write the result to a file (fps=24 is standard and sufficient for a static image)
    video_clip.write_videofile(
        output_video_path,
        fps=24,
        codec="libx264",
        audio_codec="aac",
        logger=None # Suppress the noisy moviepy output, enable if debugging needed
    )
    
    # Close clips to free resources
    audio_clip.close()
    image_clip.close()
    video_clip.close()
    print("Video generation complete.")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Generate a simple video from an image and text.")
    parser.add_argument("--text", type=str, required=True, help="Text to convert to speech.")
    parser.add_argument("--image", type=str, required=True, help="Path to the background image.")
    parser.add_argument("--output", type=str, default="output_video.mp4", help="Output video path.")
    
    args = parser.parse_args()
    
    temp_audio = "temp_audio.mp3"
    
    try:
        text_to_speech(args.text, temp_audio)
        if not os.path.exists(args.image):
             print(f"Error: Background image not found at {args.image}")
             exit(1)
        create_video_from_image_and_audio(args.image, temp_audio, args.output)
    finally:
        if os.path.exists(temp_audio):
            os.remove(temp_audio)
