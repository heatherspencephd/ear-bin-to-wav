# EAR `.bin` to `.wav` Converter

A lightweight Python script to batch-convert raw binary (`.bin`) acoustic recordings from an Ecological Acoustic Recorder (EAR) into standard `.wav` audio files.

## Requirements
- **Python 3.x**
- Uses Python's built-in standard library only (`os` and `wave`) — no external packages or `pip install` required.

## How to Use
1. Download `ear_bin_to_wav.py`.
2. Open the script in any text editor or Python IDE and update the configuration variables at the top:
   - **`bin_folder`**: Path to the folder containing your `.bin` files.
   - **`filename_suffix`** *(optional)*: Text to append before `.wav` (for example, `'_site201206'`), or leave as `''` to keep the original filename.
3. Verify the audio parameters match your EAR deployment settings:
   - `setnchannels(1)` — Mono audio
   - `setsampwidth(2)` — 16-bit audio (2 bytes per sample)
   - `setframerate(80000)` — Sample rate in Hz (default `80000` for 80 kHz)
4. Run the script:
   ```bash
   python ear_bin_to_wav.py
   ```
   Converted `.wav` files will be saved in the same folder alongside the original `.bin` files.

## Legacy MATLAB Version
Looking for the original 2015 MATLAB version used in earlier field deployments? See **[pam-matlab-legacy](https://github.com)**—shared openly for historical reproducibility and to illustrate the transition from proprietary MATLAB scripts to open-source Python tools.

## Also Available on Codeberg

Mirrors of both the open-source Python version and the legacy MATLAB version are hosted on [Codeberg](https://codeberg.org/heatherspence):

* **Python version (recommended):** [codeberg.org/heatherspence/ear-bin-to-wav](https://codeberg.org/heatherspence/ear-bin-to-wav) — A dependency-free Python 3 script for converting raw `.bin` EAR recordings to `.wav` files without a MATLAB license.
* **Legacy MATLAB version:** [codeberg.org/heatherspence/pam-matlab-legacy](https://codeberg.org/heatherspence/pam-matlab-legacy) — The original 2015 MATLAB script, archived for historical reproducibility.

## Author
Dr. Heather Spence — [HeatherSpence.net](https://heatherspence.net)
