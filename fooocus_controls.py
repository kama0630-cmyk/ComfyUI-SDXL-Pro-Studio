"""Fooocus-inspired zero-overhead control nodes for ComfyUI-SDXL-Pro-Studio.

Includes the Contrast-Preserving Decoupled Structure (CPDS) preprocessor ported from
Fooocus (created by lllyasviel, based on Cewu Lu's decolorization algorithm), plus lazy
MODEL and CONDITIONING bypass switches so disabled controls incur zero runtime overhead.
"""

from __future__ import annotations


class SDXLFooocusCPDSPreprocessor:
    """Fooocus Contrast-Preserving Decoupled Structure (CPDS) preprocessor.

    Ported from Fooocus by lllyasviel using Cewu Lu's contrast-preserving decolorization
    algorithm to extract clean grayscale structure, depth, and tonal volume maps.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "image": ("IMAGE",),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    RETURN_NAMES = ("image",)
    FUNCTION = "process"
    CATEGORY = "SDXL Pro Studio/Fooocus Controls"

    def process(self, image):
        import cv2
        import numpy as np
        import torch

        device = image.device
        img_np = (image.cpu().numpy() * 255.0).clip(0, 255).astype(np.uint8)
        results = []

        for b in range(img_np.shape[0]):
            single = img_np[b]
            raw = cv2.GaussianBlur(single, (0, 0), 0.8)
            density, boost = cv2.decolor(raw)

            raw_f = raw.astype(np.float32)
            density_f = density.astype(np.float32)
            boost_f = boost.astype(np.float32)

            offset = np.sum((raw_f - boost_f) ** 2.0, axis=2) ** 0.5
            result = density_f + offset

            v_min = np.percentile(result, 4)
            v_max = np.percentile(result, 96)
            if v_max > v_min:
                result = (result - v_min) / (v_max - v_min) * 255.0
            else:
                result = result * 0.0
            result = result.clip(0, 255).astype(np.uint8)

            result_rgb = cv2.cvtColor(result, cv2.COLOR_GRAY2RGB)
            results.append(result_rgb)

        out_np = np.stack(results, axis=0).astype(np.float32) / 255.0
        return (torch.from_numpy(out_np).to(device),)


class SDXLStudioModelSwitch:
    """Lazy ON/OFF MODEL switch: bypasses upstream IP-Adapter work completely when OFF."""

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "enabled": ("BOOLEAN", {"default": False, "label_on": "ON (Apply)", "label_off": "OFF (Bypass)"}),
                "original": ("MODEL", {"lazy": True}),
            },
            "optional": {
                "processed": ("MODEL", {"lazy": True}),
            },
        }

    RETURN_TYPES = ("MODEL",)
    RETURN_NAMES = ("model",)
    FUNCTION = "switch"
    CATEGORY = "SDXL Pro Studio/Fooocus Controls"

    def check_lazy_status(self, enabled, original=None, processed=None):
        if enabled:
            return ["processed"] if processed is None else []
        return ["original"] if original is None else []

    def switch(self, enabled, original=None, processed=None):
        if enabled and processed is not None:
            return (processed,)
        return (original,)


class SDXLStudioConditioningSwitch:
    """Lazy ON/OFF CONDITIONING switch: bypasses upstream ControlNet work completely when OFF."""

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "enabled": ("BOOLEAN", {"default": False, "label_on": "ON (Apply)", "label_off": "OFF (Bypass)"}),
                "original_pos": ("CONDITIONING", {"lazy": True}),
                "original_neg": ("CONDITIONING", {"lazy": True}),
            },
            "optional": {
                "processed_pos": ("CONDITIONING", {"lazy": True}),
                "processed_neg": ("CONDITIONING", {"lazy": True}),
            },
        }

    RETURN_TYPES = ("CONDITIONING", "CONDITIONING")
    RETURN_NAMES = ("positive", "negative")
    FUNCTION = "switch"
    CATEGORY = "SDXL Pro Studio/Fooocus Controls"

    def check_lazy_status(self, enabled, original_pos=None, original_neg=None, processed_pos=None, processed_neg=None):
        needed = []
        if enabled:
            if processed_pos is None:
                needed.append("processed_pos")
            if processed_neg is None:
                needed.append("processed_neg")
        else:
            if original_pos is None:
                needed.append("original_pos")
            if original_neg is None:
                needed.append("original_neg")
        return needed

    def switch(self, enabled, original_pos=None, original_neg=None, processed_pos=None, processed_neg=None):
        if enabled and processed_pos is not None and processed_neg is not None:
            return (processed_pos, processed_neg)
        return (original_pos, original_neg)
