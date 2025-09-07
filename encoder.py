from pathlib import Path
import cv2
import numpy as np

# -------------------------
# Utility functions
# -------------------------

# Convert text to binary string
def text_to_bin(text):
    return ''.join(format(ord(c), '08b') for c in text)

# Convert binary string to text
def bin_to_text(binary):
    chars = [binary[i:i+8] for i in range(0, len(binary), 8)]
    return ''.join(chr(int(char, 2)) for char in chars)

# -------------------------
# Encoding
# -------------------------
def encode_text_in_video(input_video_path, output_video_path, text):
    cap = cv2.VideoCapture(str(input_video_path))
    if not cap.isOpened():
        print("Error opening video file:", input_video_path)
        return

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    fps = cap.get(cv2.CAP_PROP_FPS)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    out = cv2.VideoWriter(str(output_video_path), fourcc, fps, (width, height))

    binary_text = text_to_bin(text) + '1111111111111110'  # End delimiter
    data_index = 0
    data_len = len(binary_text)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        for row in range(frame.shape[0]):
            for col in range(frame.shape[1]):
                if data_index < data_len:
                    pixel = frame[row, col]
                    pixel[0] = (pixel[0] & 254) | int(binary_text[data_index])  # LSB of blue
                    frame[row, col] = pixel
                    data_index += 1
                else:
                    break
            if data_index >= data_len:
                break

        out.write(frame)
        if data_index >= data_len:
            # Write remaining frames without modification
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                out.write(frame)
            break

    cap.release()
    out.release()
    print(f"✅ Encoding complete. Output saved to: {output_video_path}")

# -------------------------
# Decoding
# -------------------------
def decode_text_from_video(video_path):
    cap = cv2.VideoCapture(str(video_path))
    if not cap.isOpened():
        print("❌ Error: Could not open video file:", video_path)
        return None

    binary_data = ''
    delimiter = '1111111111111110'

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        for row in range(frame.shape[0]):
            for col in range(frame.shape[1]):
                pixel = frame[row, col]
                binary_data += str(pixel[0] & 1)  # LSB of blue
                if binary_data.endswith(delimiter):
                    cap.release()
                    return bin_to_text(binary_data[:-len(delimiter)])

    cap.release()
    return bin_to_text(binary_data)

# -------------------------
# Main
# -------------------------
if __name__ == "__main__":
    BASE_DIR = Path(__file__).resolve().parent

    # Example: encoding (optional)
    input_video = BASE_DIR / "sample.mp4"          # your input video in same folder
    output_video = BASE_DIR / "encoded_output.avi" # encoded video will be created here
    secret_text = "12345"

    # Uncomment to run encoding if you want
    encode_text_in_video(input_video, output_video, secret_text)

    # Always decode from your phone-recorded video
    decode_path = Path(r"D:\Rhea\JobSwitchStudy\Encoder-Decoder-Project\decode.mp4")

    decoded_text = decode_text_from_video(decode_path)
    if decoded_text:
        print("🔍 Decoded text:", decoded_text)
