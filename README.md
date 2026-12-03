# OpenCV Image Resizer & Loader

A Python and **OpenCV** utility that loads an image in color, displays it in a window, and resizes grayscale and unchanged versions by a configurable scale factor while printing their pixel arrays and shapes.

## Features
- **Configurable Input & Scale:** Set `IMAGE_PATH` for your target image and `SCALE_FACTOR` (default `0.3`) for proportional resizing.
- **Multiple OpenCV Read Modes:** Inspects both grayscale (`cv2.IMREAD_GRAYSCALE`) and unchanged (`cv2.IMREAD_UNCHANGED`) scaled outputs along with `.shape`.
- **Safe File & Window Handling:** Checks file existence and image decoding, and closes preview windows cleanly on key press.

## Result

<div align="center">
<img src="Result/input.jpg" width="200">
  <img src="Result/input_color.jpg" width="200">
  <img src="Result/input_gray.jpg" width="200">
  <img src="Result/input_gray_scaled.jpg" width="200">
  <img src="Result/input_unchanged.jpg" width="200">
   <img src="Result/input_unchanged_scaled.jpg" width="200">
</div>

## Prerequisites
- **Python 3.8+**
- **OpenCV (`opencv-python`)**:
  ```bash
  pip install opencv-python
