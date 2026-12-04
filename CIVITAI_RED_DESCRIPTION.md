# SDXL Pro Studio — Zero-Error 4-Stage Fast Preview & Polish + Optional Fooocus 4-in-1 Controls

> **v1.0.1 Release** — Works on **any SDXL-capable GPU** (**8GB+ VRAM recommended**). `Zone 2-B` (`LoadImage` + `VAEEncode` + `VAEEncodeForInpaint`) and all optional detailers, upscalers, and Fooocus control loaders ship **bypassed by default** so a first-time Pure T2I run works with **just 1 standard SDXL checkpoint and zero validation errors** — even without `example.png`.  
> **Verification Environment:** Tested and verified on **NVIDIA RTX 3080 Ti (12GB VRAM)**.

![SDXL Pro Studio](https://raw.githubusercontent.com/kama0630-cmyk/ComfyUI-SDXL-Pro-Studio/main/assets/banner_sdxl_pro_studio.png)

---

## Visual Quick-Start (Zero-Error Setup in 3 Clicks)

Drop **any standard SDXL checkpoint** into `ComfyUI/models/checkpoints/`, install the custom node pack via ComfyUI-Manager / Registry or GitHub, load [`SDXL_Pro_Studio_EN.json`](https://github.com/kama0630-cmyk/ComfyUI-SDXL-Pro-Studio/blob/main/workflows/SDXL_Pro_Studio_EN.json), and click **Queue Prompt**:

![Visual Quick-Start Cheat Sheet](https://raw.githubusercontent.com/kama0630-cmyk/ComfyUI-SDXL-Pro-Studio/main/assets/showcase_3_visual_quickstart.png)

* **No specific checkpoint or LoRA promoted or required** — `Power Lora Loader` ships empty (0 missing-LoRA errors).
* **Zero collision with `ComfyUI-Krea2-Studio-Pack`** — all 9 custom nodes use independent `SDXLStudio*` / `SDXLFooocus*` class IDs.
* **Built-in SageAttention safe fallback** — systems without `sageattention` never crash.

---

## Key Features

### 1. Step A (WHICH) vs. Step B (WHEN) — 4-Stage Fast Preview & Selective Polish
* **Step A · `WHICH` Tools (`Fast Groups Bypasser`)**: Toggle `Zone 2-B` (External Image / I2I / Inpaint), `Zone 4-0..4-5` (SAM / Face / Eyes / Hands / Feet / Optional NSFW Anatomy), `Zone 5` (1.5x Refiner), or `Zone 7` (Fooocus Controls) ON together with their loaders in 1 click. All optional loaders start bypassed.
* **Step B · `WHEN` to Run (`SDXLStudioPreviewPolishSwitch`)**:
  1. **`1: [Fast Preview] Draft Roll`** — Runs Stage 1 sampling only (`28 steps`, `PAG 2.5`, `RescaleCFG 0.7`, `SDXL Detail Daemon`), caches the draft in RAM, and blocks downstream detailers & disk saving so `output/` stays clean.
  2. **`2: [Instant Save]`** — Skips Stage 1 sampling and detailers in `0.00s` and saves the RAM-cached draft immediately.
  3. **`3: [Polish & Save]`** — `0.00s` skips Stage 1 and runs **only** the `Zone 4-0..4-5` Detailers or `Zone 5` 1.5x Full-Frame Refiner + Quality Master Finisher you toggled ON in Step A.
  4. **`4: [External Image]`** — Toggle `Zone 2-B` **ON** in Step A, load an external image in `LoadImage`, equip desired detailers, and run.

![Stage 1 Draft vs Stage 3 Polish Proof](https://raw.githubusercontent.com/kama0630-cmyk/ComfyUI-SDXL-Pro-Studio/main/assets/showcase_1_preview_vs_polish.png)

### 2. Optional Fooocus 4-in-1 Controls (Zone 7 — Zero Overhead When OFF)
Bypassed by default (`0%` VRAM / `0` missing-file errors). Enable Zone 7 in `Selective Zone Switch` and toggle ON only the switches you want:
* **ImagePrompt** (`IP-Adapter Plus SDXL`): style, palette, and lighting transfer
* **FaceSwap** (`IP-Adapter Plus Face SDXL`): facial structure transfer
* **CPDS** (`SDXLFooocusCPDSPreprocessor` + Fooocus XL CPDS ControlNet): contrast-preserving grayscale structure & depth lock
* **PyraCanny** (`PyraCannyPreprocessor` + Stability AI Canny Control-LoRA): crisp multi-scale edge lock

![Optional Fooocus 4-in-1 Controls Proof](https://raw.githubusercontent.com/kama0630-cmyk/ComfyUI-SDXL-Pro-Studio/main/assets/showcase_2_fooocus_controls.png)

---

## Installation

### Option 1 — ComfyUI-Manager / Comfy Registry (1-Click, Recommended)
* **ComfyUI-Manager**: Search for **`SDXL Pro Studio`** (or click **`Install Missing Custom Nodes`** after dropping `SDXL_Pro_Studio_EN.json` onto ComfyUI).
* **Comfy CLI**: `comfy node install sdxl-pro-studio`

### Option 2 — Manual `git clone`
1. **Install This Custom Node Pack (Required)**:  
   https://github.com/kama0630-cmyk/ComfyUI-SDXL-Pro-Studio
   ```bash
   cd ComfyUI/custom_nodes
   git clone https://github.com/kama0630-cmyk/ComfyUI-SDXL-Pro-Studio.git
   cd ComfyUI-SDXL-Pro-Studio
   pip install -r requirements.txt
   ```
2. **Community Node Packs (via ComfyUI Manager)**:
   * **Required**: `rgthree-comfy`, `ComfyUI-Impact-Pack` + `ComfyUI-Impact-Subpack` (for Zone 4), `ComfyUI_UltimateSDUpscale` (for Zone 5), `ComfyUI-KJNodes`, `ComfyUI-Easy-Use`
   * **Optional (Zone 7 Fooocus Controls)**: `ComfyUI_IPAdapter_plus`, `comfyui_controlnet_aux`

---

## Optional Models (1-Command Downloader on GitHub)

Base T2I / I2I / Inpaint generation works with **just an SDXL checkpoint**. If you want to enable Zone 4 Detailers, Zone 5 1.5x Refiner, or Zone 7 Fooocus Controls, grab `download_optional_models.py` from the GitHub repository and run:

```bash
python download_optional_models.py --group detailers
python download_optional_models.py --group upscaler
python download_optional_models.py --group fooocus
# Or interactive menu:
python download_optional_models.py
```

---

## Credits & Attribution
Integrated workflow rig and controller nodes built upon open-source work by **lllyasviel / Fooocus** (CPDS), **h94** (SDXL IP-Adapter & CLIP Vision), **Stability AI** (Canny Control-LoRA), **cubiq**, **Fannovel16**, **rgthree**, **ltdrdata**, **kijai**, **ssitu**, **yolain**, **xinntao / ai-forever**, **Bingsu**, and **Meta** (SAM).

MIT License — full source, node documentation, and official download table at:  
https://github.com/kama0630-cmyk/ComfyUI-SDXL-Pro-Studio
