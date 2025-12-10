from PIL import ImageGrab, Image
import os

def process_screenshot():
    # 1. Take screenshot
    screenshot = ImageGrab.grab()

    # 2. Convert to black & white
    bw_image = screenshot.convert("L")  # grayscale

    # 3. Flip the image (vertical)
    flipped = bw_image.transpose(Image.FLIP_TOP_BOTTOM)

    # 4. Compress + Save
    desktop = os.path.join(os.path.expanduser("~"), "Desktop")
    save_path = os.path.join(desktop, "processed_screenshot.jpg")

    flipped.save(save_path, "JPEG", quality=40, optimize=True)

    print(f"Saved to: {save_path}")

if __name__ == "__main__":
    process_screenshot()

    

