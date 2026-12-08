# SDXL Pro Studio — 1-Click LED Cockpit, SeedVR2 2K & Fooocus 4-in-1 Controls

> **v2.0 Release** — Works on **any SDXL-capable GPU** (**8–12GB+ VRAM recommended**). All optional detailers (`Zone 4-1..4-5`), SeedVR2 (`Zone 5-1..5-2`), and Fooocus controls (`Zone 6`) ship **bypassed / lazy-skipped by default** so a first-time Pure T2I run works with **just 1 standard SDXL checkpoint and zero validation errors**.  
> **Verification Environment:** Tested and verified on **NVIDIA RTX 3080 Ti (12GB VRAM)**.

![SDXL Pro Studio V2.0](https://raw.githubusercontent.com/kama0630-cmyk/ComfyUI-SDXL-Pro-Studio/main/assets/banner_sdxl_pro_studio.png)

---

## Visual Quick-Start (Zero-Error Setup in 3 Clicks)

Drop **any standard SDXL checkpoint** into `ComfyUI/models/checkpoints/`, install the custom node pack via ComfyUI-Manager / Registry or GitHub, load [`SDXL_Pro_Studio_v2.0.json`](https://github.com/kama0630-cmyk/ComfyUI-SDXL-Pro-Studio/blob/main/workflows/SDXL_Pro_Studio_v2.0.json), and click **Queue Prompt**:

![Visual Quick-Start Cheat Sheet](https://raw.githubusercontent.com/kama0630-cmyk/ComfyUI-SDXL-Pro-Studio/main/assets/showcase_3_visual_quickstart.png)

* **Using Your Own SDXL Checkpoint or LoRAs?** Defaults (`sd_xl_base_1.0.safetensors`) are NOT mandatory — swap freely to RealVisXL, JuggernautXL, CyberRealisticXL, Pony/Illustrious, or NovaAnimeXL in `[1-1]`, and drop your LoRAs into the empty 5-slot `Power Lora Loader`.
* **14-Loader 1-Click Auto-Download (`properties.models`) + `cnr_id`:** Missing custom nodes and optional models resolve cleanly inside ComfyUI.
* **Zero Collision & Built-in Safe Fallback:** All 11 custom nodes use independent `SDXLStudio*` / `SDXLFooocus*` IDs with automatic `SageAttention` fallback.

---

## Key Features (V2.0)

### 1. Golden 2-Switch Rule (`[2-7] WHICH` × `[2-6] WHEN`) + LED Cockpit UI (`sdxl_studio_cockpit.js`)
* **`[2-7]` Selective Zone Switch (`WHICH` Tools)**: Toggle `Zone 4-1..4-5` (Face / Eyes / Hands / Feet / Custom Anatomy Slot), `Zone 5-1` (SeedVR2 `1.0x` Super-Sampling), or `Zone 5-2` (`2K` Promote) ON in 1 click. All 7 optional groups start bypassed.
* **`[2-6]` 4-Stage Preview & Polish Switch (`WHEN` to Run)**:
  1. **`1: [Fast Preview] Draft Roll`** — Runs Stage 1 only (`dpmpp_2m_sde + karras`, `28 steps`, `CFG 6.0`, `PAG 2.0 + CFGZeroStar + Log-Sigma DetailDaemon`, **1.86x faster at ~12.5s**), caches in RAM & `ComfyUI/temp/`, and blocks disk saves. *(Draft Recovery Tip: Mode 1 rolls remain in `ComfyUI/temp/` until restart!)*
  2. **`2: [Instant Save]`** — `0.00s` skip; saves the RAM-cached draft immediately.
  3. **`3: [Polish & Save]`** — `0.00s` skips Stage 1 and runs **only** the `Zone 4` detailers or `Zone 5-1 / 5-2 SeedVR2 3B INT8` (`1.0x` or `2K`) enabled in `[2-7]`.
  4. **`4: [External Image]`** — Load any external image in `[2-5] LoadImage`, enable desired detailers / SeedVR2, and run.
* **Clean 4-Zone Bus (`#201~#205`)**: Isolates `Zone 4` detailers from `PAG`, `DetailDaemon`, and `Zone 6` controls so crops stay sharp without artifacts.

![Stage 1 Draft vs Stage 2 Detailer + SeedVR2 2K Proof](https://raw.githubusercontent.com/kama0630-cmyk/ComfyUI-SDXL-Pro-Studio/main/assets/showcase_1_preview_vs_polish.png)

### 2. Optional Fooocus 4-in-1 Controls (Zone 6 — Zero Overhead When OFF)
Lazy-switched (`0%` VRAM / `0` missing-file errors when `False`). Toggle ON only the switches you want:
* **ImagePrompt** (`IP-Adapter Plus SDXL`): style, palette, and lighting transfer
* **FaceSwap** (`IP-Adapter Plus Face SDXL`): facial structure transfer
* **CPDS** (`SDXLFooocusCPDSPreprocessor` + Fooocus XL CPDS ControlNet): contrast-preserving grayscale structure & depth lock (great for photo-to-anime cross-style locking)
* **PyraCanny** (`PyraCannyPreprocessor` + Stability AI Canny Control-LoRA): crisp multi-scale edge lock

![Optional Fooocus 4-in-1 Controls Proof](https://raw.githubusercontent.com/kama0630-cmyk/ComfyUI-SDXL-Pro-Studio/main/assets/showcase_2_fooocus_controls.png)

---

## Installation & Optional Models

* **ComfyUI-Manager / Registry (1-Click):** Search **`SDXL Pro Studio`** or run `comfy node install sdxl-pro-studio`, then press `Ctrl + F5` in your browser.
* **GitHub & 1-Command Downloader:** https://github.com/kama0630-cmyk/ComfyUI-SDXL-Pro-Studio
  ```bash
  python download_optional_models.py --group detailers
  python download_optional_models.py --group seedvr2
  python download_optional_models.py --group fooocus
  ```

MIT License — Credits: **ByteDance / Comfy-Org** (SeedVR2), **lllyasviel / Fooocus** (CPDS), **WeichenFan** (`CFGZeroStar`), **h94**, **Stability AI**, **cubiq**, **Fannovel16**, **rgthree**, **ltdrdata**, **kijai**, **yolain**, **numz**, **Bingsu**, and **Meta** (SAM).
