import os
import wave

# Set the path to the folder containing your .BIN files
bin_folder = r'path/to/your/bin_folder'

# Optional text to append to the output filename before .wav (leave as '' for none)
filename_suffix = ''  # e.g., '_contoy201206'

# Loop through all files in the folder
for filename in os.listdir(bin_folder):
    # Only process .bin files (ignores existing .wav or system files)
    if filename.lower().endswith('.bin'):
        bin_path = os.path.join(bin_folder, filename)
        
        # Create a WAV filename based on the original BIN filename
        wav_filename = os.path.splitext(filename)[0] + filename_suffix + '.wav'
        wav_path = os.path.join(bin_folder, wav_filename)
        
        with open(bin_path, 'rb') as bin_file:
            with wave.open(wav_path, 'wb') as wav_file:
                # Set WAV parameters to match EAR recording settings
                wav_file.setnchannels(1)      # 1 = mono audio
                wav_file.setsampwidth(2)      # 2 bytes = 16-bit audio
                wav_file.setframerate(80000)  # Sample rate in Hz (e.g., 80000 = 80 kHz)
                
                # Write raw binary audio data to the WAV file
                wav_file.writeframes(bin_file.read())

print("Conversion complete.")
