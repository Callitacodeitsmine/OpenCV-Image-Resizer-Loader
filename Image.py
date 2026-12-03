from pathlib import Path
import cv2


def load_image(image_path: str, flags: int = cv2.IMREAD_COLOR):
    """Validate and load an image with OpenCV using the specified flag."""
    source_file = Path(image_path)
    if not source_file.exists():
        raise FileNotFoundError(
            f"Image file '{source_file}' was not found. "
            "Update 'IMAGE_PATH' with your image file name or path (e.g., 'sample.jpg')."
        )

    img = cv2.imread(str(source_file), flags)
    if img is None:
        raise ValueError(
            f"Could not read image '{source_file}'. "
            "Provide a valid image file such as .jpg, .jpeg, or .png."
        )
    return img


def inspect_image_modes(image_path: str, scale_factor: float = 0.3, show_window: bool = True) -> None:
    """Display an image and print scaled array values and shapes across OpenCV read modes."""
    color_img = load_image(image_path, cv2.IMREAD_COLOR)

    if show_window:
        cv2.imshow(Path(image_path).name, color_img)
        print("Window opened. Press any key in the image window to close it.")
        cv2.waitKey(0)
        cv2.destroyAllWindows()

    # Grayscale mode (flag 0 / cv2.IMREAD_GRAYSCALE)
    gray_img = load_image(image_path, cv2.IMREAD_GRAYSCALE)
    gray_scaled = cv2.resize(gray_img, (0, 0), fx=scale_factor, fy=scale_factor)
    print(f"--- Grayscale (scale={scale_factor}) ---")
    print(gray_scaled)
    print("Shape:", gray_scaled.shape)

    # Unchanged mode (flag -1 / cv2.IMREAD_UNCHANGED)
    unchanged_img = load_image(image_path, cv2.IMREAD_UNCHANGED)
    unchanged_scaled = cv2.resize(unchanged_img, (0, 0), fx=scale_factor, fy=scale_factor)
    print(f"--- Unchanged (scale={scale_factor}) ---")
    print(unchanged_scaled)
    print("Shape:", unchanged_scaled.shape)


if __name__ == "__main__":
    # Replace "your_image.jpg" with the name or path of your target image.
    IMAGE_PATH = "your_image.jpg"
    SCALE_FACTOR = 0.3

    inspect_image_modes(
        image_path=IMAGE_PATH,
        scale_factor=SCALE_FACTOR,
        show_window=True,
    )
