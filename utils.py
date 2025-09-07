"""utils.py — small helper functions for preprocessing and aggregating decoded results."""
import cv2
import numpy as np
from collections import Counter




def preprocess_for_qr(img: np.ndarray) -> np.ndarray:
# convert to grayscale and apply mild denoise + adaptive threshold
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# resize smaller or larger to help detection
h, w = gray.shape
scale = 1.0
if max(h, w) < 600:
    scale = 600.0 / max(h, w)
    gray = cv2.resize(gray, (int(w*scale), int(h*scale)))
    # bilateral filter keeps edges
    gray = cv2.bilateralFilter(gray, 9, 75, 75)
    # adaptive threshold can help when lighting is uneven
    th = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
    cv2.THRESH_BINARY, 11, 2)
# return color image for decoders that expect 3 channels
return cv2.cvtColor(th, cv2.COLOR_GRAY2BGR)




def majority_vote(strings):
# strings: iterable of decoded strings (may contain empty or None)
    cnt = Counter([s for s in strings if s])
if not cnt:
    return None
most, freq = cnt.most_common(1)[0]
return most