"""
Script to generate synthetic test images with ground truth for segmentation evaluation.
This ensures we have controlled data for testing our segmentation algorithms.
"""

import numpy as np
from PIL import Image, ImageDraw
import os


def generate_simple_shapes(output_dir='data/images', gt_dir='data/ground_truth'):
    """Generate simple geometric shapes with corresponding ground truth masks."""

    os.makedirs(output_dir, exist_ok=True)
    os.makedirs(gt_dir, exist_ok=True)

    # Image 1: Circle
    img1 = Image.new('RGB', (300, 300), color='white')
    draw1 = ImageDraw.Draw(img1)
    draw1.ellipse([75, 75, 225, 225], fill='red', outline='darkred', width=2)
    img1.save(f'{output_dir}/circle.png')

    # Ground truth for circle
    gt1 = Image.new('L', (300, 300), color=0)
    draw_gt1 = ImageDraw.Draw(gt1)
    draw_gt1.ellipse([75, 75, 225, 225], fill=255)
    gt1.save(f'{gt_dir}/circle_gt.png')

    # Image 2: Multiple shapes
    img2 = Image.new('RGB', (400, 400), color='white')
    draw2 = ImageDraw.Draw(img2)
    draw2.rectangle([50, 50, 150, 150], fill='blue', outline='darkblue', width=2)
    draw2.ellipse([200, 200, 350, 350], fill='green', outline='darkgreen', width=2)
    draw2.polygon([300, 50, 250, 150, 350, 150], fill='yellow', outline='orange', width=2)
    img2.save(f'{output_dir}/shapes.png')

    # Ground truth for shapes
    gt2 = Image.new('L', (400, 400), color=0)
    draw_gt2 = ImageDraw.Draw(gt2)
    draw_gt2.rectangle([50, 50, 150, 150], fill=255)
    draw_gt2.ellipse([200, 200, 350, 350], fill=255)
    draw_gt2.polygon([300, 50, 250, 150, 350, 150], fill=255)
    gt2.save(f'{gt_dir}/shapes_gt.png')

    # Image 3: Rectangle with noise
    img3 = np.ones((300, 400, 3), dtype=np.uint8) * 255
    img3[100:250, 100:300] = [0, 100, 200]
    # Add some Gaussian noise
    noise = np.random.normal(0, 15, img3.shape).astype(np.int16)
    img3 = np.clip(img3.astype(np.int16) + noise, 0, 255).astype(np.uint8)
    Image.fromarray(img3).save(f'{output_dir}/rectangle_noisy.png')

    # Ground truth for rectangle
    gt3 = np.zeros((300, 400), dtype=np.uint8)
    gt3[100:250, 100:300] = 255
    Image.fromarray(gt3).save(f'{gt_dir}/rectangle_noisy_gt.png')

    # Image 4: Cells-like structures
    img4 = Image.new('RGB', (400, 400), color=(240, 240, 240))
    draw4 = ImageDraw.Draw(img4)

    # Draw several circular "cells"
    cells = [
        (100, 100, 40),
        (250, 120, 35),
        (180, 220, 45),
        (300, 280, 38),
        (120, 300, 42)
    ]

    for x, y, r in cells:
        draw4.ellipse([x-r, y-r, x+r, y+r], fill=(80, 120, 180), outline=(50, 80, 150), width=2)

    img4.save(f'{output_dir}/cells.png')

    # Ground truth for cells
    gt4 = Image.new('L', (400, 400), color=0)
    draw_gt4 = ImageDraw.Draw(gt4)
    for x, y, r in cells:
        draw_gt4.ellipse([x-r, y-r, x+r, y+r], fill=255)
    gt4.save(f'{gt_dir}/cells_gt.png')

    print("✓ Generated 4 test images with ground truth")
    print(f"  - Images saved to: {output_dir}/")
    print(f"  - Ground truth saved to: {gt_dir}/")


if __name__ == '__main__':
    generate_simple_shapes()
