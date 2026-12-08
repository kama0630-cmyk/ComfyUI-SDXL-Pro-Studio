#!/usr/bin/env python3
"""Optional model downloader for ComfyUI-SDXL-Pro-Studio.

Downloads optional Fooocus control models (IP-Adapter, CLIP Vision, CPDS, PyraCanny),
detailer models (SAM ViT-B, face/hand YOLO detectors), and RealESRGAN 2x upscaler from
official Hugging Face / GitHub / Meta releases into ComfyUI/models/.

Zero third-party checkpoints or LoRAs are bundled or promoted. Standard SDXL base
generation works with any SDXL checkpoint alone; these models are only needed when you
enable the optional Zone 4, Zone 5, or Zone 7 groups.
"""

from __future__ import annotations

import argparse
import pathlib
import sys
import urllib.request
from dataclasses import dataclass


@dataclass(frozen=True)
class ModelSpec:
    key: str
    group: str
    rel_path: str
    url: str
    description: str


MODELS: list[ModelSpec] = [
    # Group: fooocus (Zone 7 Optional Controls)
    ModelSpec(
        key="clip_vision_h",
        group="fooocus",
        rel_path="clip_vision/clip_vision_h.safetensors",
        url="https://huggingface.co/h94/IP-Adapter/resolve/main/models/image_encoder/model.safetensors",
        description="CLIP Vision ViT-H encoder (shared by IP-Adapter ImagePrompt & FaceSwap)",
    ),
    ModelSpec(
        key="ip_adapter_plus",
        group="fooocus",
        rel_path="ipadapter/ip-adapter-plus_sdxl_vit-h.safetensors",
        url="https://huggingface.co/h94/IP-Adapter/resolve/main/sdxl_models/ip-adapter-plus_sdxl_vit-h.safetensors",
        description="IP-Adapter Plus SDXL (ImagePrompt style/composition reference)",
    ),
    ModelSpec(
        key="ip_adapter_face",
        group="fooocus",
        rel_path="ipadapter/ip-adapter-plus-face_sdxl_vit-h.safetensors",
        url="https://huggingface.co/h94/IP-Adapter/resolve/main/sdxl_models/ip-adapter-plus-face_sdxl_vit-h.safetensors",
        description="IP-Adapter Plus Face SDXL (FaceSwap facial structure transfer)",
    ),
    ModelSpec(
        key="fooocus_cpds",
        group="fooocus",
        rel_path="controlnet/fooocus_xl_cpds_128.safetensors",
        url="https://huggingface.co/lllyasviel/misc/resolve/main/fooocus_xl_cpds_128.safetensors",
        description="Fooocus XL CPDS ControlNet (structure, composition & depth)",
    ),
    ModelSpec(
        key="pyracanny_lora",
        group="fooocus",
        rel_path="controlnet/control-lora-canny-rank128.safetensors",
        url="https://huggingface.co/stabilityai/control-lora/resolve/main/control-LoRAs-rank128/control-lora-canny-rank128.safetensors",
        description="Stability AI Canny Control-LoRA rank128 (for PyraCanny edge guidance)",
    ),
    # Group: detailers (Zone 4 Optional Selective Detailers)
    ModelSpec(
        key="sam_vit_b",
        group="detailers",
        rel_path="sams/sam_vit_b_01ec64.pth",
        url="https://dl.fbaipublicfiles.com/segment_anything/sam_vit_b_01ec64.pth",
        description="Meta SAM ViT-B segmenter (seamless contour masking in Zone 4-0)",
    ),
    ModelSpec(
        key="face_yolov8m",
        group="detailers",
        rel_path="ultralytics/bbox/face_yolov8m.pt",
        url="https://huggingface.co/Bingsu/adetailer/resolve/main/face_yolov8m.pt",
        description="YOLOv8m face detector (Zone 4-1 Face Detailer)",
    ),
    ModelSpec(
        key="hand_yolov8s",
        group="detailers",
        rel_path="ultralytics/bbox/hand_yolov8s.pt",
        url="https://huggingface.co/Bingsu/adetailer/resolve/main/hand_yolov8s.pt",
        description="YOLOv8s hand detector (Zone 4-3 Hands Detailer)",
    ),
    # Group: seedvr2 (Zone 5-1 / 5-2 Optional SeedVR2 3B INT8 2K Restoration)
    ModelSpec(
        key="seedvr2_3b_int8",
        group="seedvr2",
        rel_path="diffusion_models/seedvr2_3b_int8_convrot.safetensors",
        url="https://huggingface.co/Comfy-Org/SeedVR2/resolve/main/diffusion_models/seedvr2_3b_int8_convrot.safetensors",
        description="SeedVR2 3B INT8 diffusion restoration model (Zone 5-1 / 5-2)",
    ),
    ModelSpec(
        key="seedvr2_ema_vae",
        group="seedvr2",
        rel_path="vae/seedvr2_ema_vae_fp16.safetensors",
        url="https://huggingface.co/Comfy-Org/SeedVR2/resolve/main/vae/seedvr2_ema_vae_fp16.safetensors",
        description="SeedVR2 EMA VAE FP16 (Zone 5-1 / 5-2)",
    ),
]

SPECIALIZED_DETECTOR_NOTE = (
    "Note on specialized detectors (Zone 4-2 Eyes / 4-4 Feet / 4-5 Anatomy):\n"
    "  Community detectors such as Eyeful_v2-Paired.pt, foot-yolov8x-v20.pt, and\n"
    "  vagina-v4.2.pt are optional and not mirrored by this script. You can install\n"
    "  them via ComfyUI Manager / Impact Pack or Civitai into models/ultralytics/bbox/,\n"
    "  or pick any installed detector inside those Zone 4 nodes."
)


def detect_models_dir() -> pathlib.Path:
    """Resolve ComfyUI/models relative to ComfyUI/custom_nodes/ComfyUI-SDXL-Pro-Studio."""
    here = pathlib.Path(__file__).resolve()
    candidates = [
        here.parents[2] / "models",
        here.parent / "models",
        pathlib.Path.cwd() / "models",
    ]
    for cand in candidates:
        if cand.is_dir():
            return cand
    return here.parents[2] / "models"


def format_bytes(num_bytes: int) -> str:
    units = ("B", "KB", "MB", "GB")
    size = float(num_bytes)
    for unit in units:
        if size < 1024.0 or unit == units[-1]:
            return f"{size:.1f} {unit}"
        size /= 1024.0
    return f"{num_bytes} B"


def download_file(spec: ModelSpec, models_dir: pathlib.Path, force: bool = False) -> None:
    dest = models_dir / spec.rel_path
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and not force:
        print(f"[SKIP] {spec.key}: already exists at {dest}")
        return

    tmp_path = dest.with_name(dest.name + ".part")
    print(f"[DOWN] {spec.key} -> {dest}")
    print(f"       URL: {spec.url}")

    req = urllib.request.Request(spec.url, headers={"User-Agent": "ComfyUI-SDXL-Pro-Studio/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp, tmp_path.open("wb") as out_f:
            total = int(resp.headers.get("Content-Length") or 0)
            downloaded = 0
            chunk_size = 1024 * 256
            while True:
                chunk = resp.read(chunk_size)
                if not chunk:
                    break
                out_f.write(chunk)
                downloaded += len(chunk)
                if total > 0:
                    pct = (downloaded / total) * 100.0
                    print(
                        f"\r       {pct:5.1f}% ({format_bytes(downloaded)} / {format_bytes(total)})",
                        end="",
                        flush=True,
                    )
                else:
                    print(f"\r       {format_bytes(downloaded)}", end="", flush=True)
        print()
        tmp_path.replace(dest)
        print(f"[DONE] Saved {dest}")
    except Exception as exc:
        if tmp_path.exists():
            tmp_path.unlink(missing_ok=True)
        print(f"\n[FAIL] {spec.key}: {exc}", file=sys.stderr)
        raise


def print_catalog(models_dir: pathlib.Path) -> None:
    print(f"Target models directory: {models_dir}\n")
    current_group = None
    for m in MODELS:
        if m.group != current_group:
            current_group = m.group
            print(f"[{current_group.upper()}]")
        exists = (models_dir / m.rel_path).exists()
        status = "INSTALLED" if exists else "missing"
        print(f"  - {m.key:16s} [{status:9s}] -> {m.rel_path}")
        print(f"    {m.description}")
        print(f"    {m.url}")
    print("\n" + SPECIALIZED_DETECTOR_NOTE)


def interactive_select(models_dir: pathlib.Path, force: bool) -> int:
    print("=== SDXL Pro Studio — Optional Model Downloader ===")
    print(f"Models directory: {models_dir}\n")
    print("Choose a group to download:")
    print("  1. fooocus   — Zone 6 Fooocus 4-in-1 Controls (CLIP Vision, IP-Adapter Plus/Face, CPDS, PyraCanny)")
    print("  2. detailers — Zone 4 Detailers core (SAM ViT-B, face_yolov8m, hand_yolov8s)")
    print("  3. seedvr2   — Zone 5-1/5-2 SeedVR2 3B INT8 2K Restoration (UNET + EMA VAE)")
    print("  4. all       — Download all optional models above")
    print("  5. list      — Show status & URLs only")
    print("  0. exit\n")

    choice = input("Enter choice [0-5]: ").strip()
    mapping = {
        "1": "fooocus",
        "2": "detailers",
        "3": "seedvr2",
        "4": "all",
    }
    if choice == "0" or not choice:
        return 0
    if choice == "5":
        print_catalog(models_dir)
        return 0
    if choice not in mapping:
        print(f"Invalid selection: {choice}", file=sys.stderr)
        return 1

    group = mapping[choice]
    selected = MODELS if group == "all" else [m for m in MODELS if m.group == group]
    for spec in selected:
        download_file(spec, models_dir, force=force)
    print("\n" + SPECIALIZED_DETECTOR_NOTE)
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Download optional Fooocus, Detailer, and Upscaler models for ComfyUI-SDXL-Pro-Studio."
    )
    parser.add_argument(
        "--models-dir",
        type=pathlib.Path,
        default=None,
        help="Path to ComfyUI/models directory (auto-detected by default).",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="List all optional models, target paths, URLs, and local status without downloading.",
    )
    parser.add_argument(
        "--group",
        choices=["fooocus", "detailers", "seedvr2", "upscaler", "all"],
        default=None,
        help="Download all models in the specified group ('upscaler' is an alias for 'seedvr2').",
    )
    parser.add_argument(
        "--item",
        action="append",
        choices=[m.key for m in MODELS],
        default=None,
        help="Download specific model key(s). Can be repeated.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Re-download even if the target file already exists.",
    )
    args = parser.parse_args(argv)

    models_dir = args.models_dir.resolve() if args.models_dir else detect_models_dir()

    if args.list:
        print_catalog(models_dir)
        return 0

    if not args.group and not args.item:
        return interactive_select(models_dir, force=args.force)

    targets: list[ModelSpec] = []
    if args.group:
        if args.group == "all":
            targets.extend(MODELS)
        else:
            grp = "seedvr2" if args.group == "upscaler" else args.group
            targets.extend(m for m in MODELS if m.group == grp)
    if args.item:
        by_key = {m.key: m for m in MODELS}
        for k in args.item:
            if by_key[k] not in targets:
                targets.append(by_key[k])

    for spec in targets:
        download_file(spec, models_dir, force=args.force)
    print("\n" + SPECIALIZED_DETECTOR_NOTE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
