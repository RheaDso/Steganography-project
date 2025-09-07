import argparse

def process_video(path, max_frames=None, verbose=False):
    cap = cv2.VideoCapture(path)
frame_no = 0
decoded_strings = []


while True:
    ret, frame = cap.read()
if not ret:
    break
frame_no += 1
if max_frames and frame_no > max_frames:
    break


# Try raw first — sometimes pyzbar works well on untouched frames
results = decode_frame_pyzbar(frame)
if not results:
# Preprocess and try again
    pre = preprocess_for_qr(frame)
results = decode_frame_pyzbar(pre)
if not results:
# fallback to OpenCV's detector
    results = decode_frame_cv(frame)
if not results:
    pre = preprocess_for_qr(frame)
results = decode_frame_cv(pre)


if results:
    decoded_strings.extend(results)
if verbose:
    print(f"Frame {frame_no}: decoded -> {results}")


cap.release()
return decoded_strings




def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', '-i', required=True, help='Input video (phone-recorded)')
    parser.add_argument('--out', '-o', default='decoded_message.txt', help='Where to save the decoded message')
    parser.add_argument('--max-frames', type=int, default=None, help='Limit frames for speed')
    parser.add_argument('--verbose', action='store_true')
    args = parser.parse_args()


decoded = process_video(args.input, max_frames=args.max_frames, verbose=args.verbose)
final = majority_vote(decoded)


if final:
    with open(args.out, 'w', encoding='utf-8') as f:
        f.write(final)
    print(f"Decoded message saved to {args.out}:\n{final}")
else:
    print("No valid message decoded. Try re-recording with better lighting, less blur, or higher resolution.")



if __name__ == '__main__':
    main()