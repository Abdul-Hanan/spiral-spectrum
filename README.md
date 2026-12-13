# spiral-spectrum

Extracts an outward spiral pixel gradient from an image into a linear profile.

## What it does

1. Generates a synthetic color pattern image (or loads an optional target).
2. Computes a continuous sub-pixel Archimedean spiral starting from the exact center and moving outward.
3. Samples pixel colors along the spiral using bilinear interpolation.
4. Stretches the sampled color sequence horizontally into a continuous visual spectrum profile and saves it to disk.

## Requirements

- Python 3.7+
- OpenCV (headless)
- NumPy

## Running

```bash
pip install -r requirements.txt
python main.py
```

This will generate two artifacts locally without opening any GUI windows:
- `input_image.png`: The source synthetic image.
- `spiral_gradient.png`: The unwrapped horizontal color gradient profile.