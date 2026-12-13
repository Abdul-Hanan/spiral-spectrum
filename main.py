import os
import cv2
import numpy as np


def generate_test_image(size=300):
    """Generates a synthetic color pattern image so the script runs standalone."""
    img = np.zeros((size, size, 3), dtype=np.uint8)
    # Create concentric colored rings or a colorful gradient background
    y, x = np.ogrid[:size, :size]
    center_y, center_x = size // 2, size // 2
    dist = np.sqrt((x - center_x) ** 2 + (y - center_y) ** 2)

    # Colorful wave pattern
    img[:, :, 0] = (
        np.sin(dist / 10.0) * 127 + 128
    ).astype(np.uint8)  # Blue channel
    img[:, :, 1] = (
        np.cos(x / 20.0) * 127 + 128
    ).astype(np.uint8)  # Green channel
    img[:, :, 2] = (
        np.sin(y / 20.0) * 127 + 128
    ).astype(np.uint8)  # Red channel
    return img


def generate_spiral_path(height, width, b=2.0, theta_step=0.05):
    """Generates sub-pixel coordinate points along an Archimedean spiral

    starting from the center and moving outward.
    r = a + b * theta
    """
    center_x, center_y = width / 2.0, height / 2.0
    points = []

    theta = 0.0
    max_radius = np.hypot(center_x, center_y)

    while True:
        r = b * theta
        if r > max_radius:
            break

        x = center_x + r * np.cos(theta)
        y = center_y + r * np.sin(theta)

        # Stop if the spiral goes out of image bounds
        if x < 0 or x >= width or y < 0 or y >= height:
            break

        points.append((x, y))
        theta += theta_step

    return points


def sample_pixels_along_path(image, points):
    """Samples pixel values at precise floating-point coordinates using bilinear interpolation."""
    h, w, c = image.shape
    sampled = []

    for x, y in points:
        x0 = int(np.floor(x))
        x1 = x0 + 1
        y0 = int(np.floor(y))
        y1 = y0 + 1

        # Clip bounds safely
        x0_c = np.clip(x0, 0, w - 1)
        x1_c = np.clip(x1, 0, w - 1)
        y0_c = np.clip(y0, 0, h - 1)
        y1_c = np.clip(y1, 0, h - 1)

        # Fractional weights
        wa = (x1 - x) * (y1 - y)
        wb = (x - x0) * (y1 - y)
        wc = (x1 - x) * (y - y0)
        wd = (x - x0) * (y - y0)

        # Bilinear interpolation per channel
        pixel = (
            image[y0_c, x0_c] * wa
            + image[y0_c, x1_c] * wb
            + image[y1_c, x0_c] * wc
            + image[y1_c, x1_c] * wd
        )
        sampled.append(pixel.astype(np.uint8))

    if not sampled:
        return np.zeros((1, 1, 3), dtype=np.uint8)

    return np.array(sampled, dtype=np.uint8)


def main():
    print("Generating synthetic input image...")
    input_img = generate_test_image(size=400)
    cv2.imwrite("input_image.png", input_img)

    h, w, _ = input_img.shape
    print(f"Extracting spiral path from center of {w}x{h} image...")
    points = generate_spiral_path(h, w, b=1.5, theta_step=0.02)
    print(f"Sampled {len(points)} points along the spiral.")

    print("Sampling pixel colors...")
    profile_pixels = sample_pixels_along_path(input_img, points)

    # Reshape into a 1-pixel high horizontal gradient strip, then stretch vertically for visibility
    strip = profile_pixels.reshape(1, -1, 3)
    output_height = 100
    gradient_profile = cv2.resize(
        strip, (len(points), output_height), interpolation=cv2.INTER_NEAREST
    )

    output_path = "spiral_gradient.png"
    cv2.imwrite(output_path, gradient_profile)
    print(f"Saved horizontal spiral color profile to {output_path}")


if __name__ == "__main__":
    main()