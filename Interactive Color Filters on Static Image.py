import cv2
import numpy as np

def apply_color_filter(image, lower_bound, upper_bound):
    """Apply the specified color filter to the image."""
    filtered_image = image.copy()
    if filter_type == "red_tint":
        