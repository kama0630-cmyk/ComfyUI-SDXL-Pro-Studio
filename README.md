# ComfyUI-SDXL-Pro-Studio

![SDXL Pro Studio V2.0](assets/banner_sdxl_pro_studio.png)

An integrated, model-agnostic ComfyUI studio rig and custom node pack for **Stable Diffusion XL (SDXL)**.

**V2.0** pairs a **1-Click LED Cockpit UI** (`sdxl_studio_cockpit.js`), a **1.86x faster Stage 1 guidance stack** (`PAG 2.0 + CFGZeroStar + SDXL Log-Sigma Detail Daemon`, `28 steps · ~12.5s`), a **Clean 4-Zone Context Bus** for 5-part selective `FaceDetailer`, **SeedVR2 3B INT8** (`1.0x` super-sampling + `2K` promote switch), and **zero-overhead Fooocus 4-in-1 controls** into one streamlined workflow ([`workflows/SDXL_Pro_Studio_v2.0.json`](workflows/SDXL_Pro_Studio_v2.0.json)) — with **14-loader `properties.models` 1-click auto-download** and **zero missing-file errors** on first run.

> **Zero-Error First Run:** Model-agnostic SDXL studio rig. All optional detailers (`Zone 4-1..4-5`), SeedVR2 (`Zone 5-1..5-2`), and Fooocus controls (`Zone 6`) are **bypassed / lazy-skipped by default** so base generation works with **just 1 SDXL checkpoint**.  

## Visual Quick-Start (Zero-Error Setup in 3 Clicks)

![Visual Quick-Start Cheat Sheet](assets/showcase_3_visual_quickstart.png)

---

## Key Features (V2.0)

1. **Zero-Error First Run & Custom Checkpoint / LoRA Freedom**
   - Defaults to `sd_xl_base_1.0.safetensors` (with 1-click auto-download) and an **empty 5-slot `Power Lora Loader`** — or pick **any SDXL checkpoint** (RealVisXL, JuggernautXL, CyberRealisticXL, Pony/Illustrious, etc.) and drop your own LoRAs.
   - All 14 optional loaders embed `properties.models` for automatic 1-click download inside ComfyUI, and every optional zone starts bypassed so missing extras never cause validation errors.

2. **1-Click LED Cockpit UI (`sdxl_studio_cockpit.js`) & Golden 2-Switch Rule**
   - Interactive LED buttons for **4-Stage Preview & Polish** (`[2-6]`), clickable **Resolution Cards + `Swap W <-> H`** (`[2-3]`), **T2I / I2I / Inpaint Mode Switch** (`[2-4]`), and **5 In-Canvas Scrollbook Guides**.
   - **Mode 1 (`Fast Preview`)**: Runs Stage 1 sampling only, caches in RAM + `ComfyUI/temp/` (rescues earlier drafts until restart), and blocks disk saves to keep `output/` clean.
   - **Mode 2 (`Instant Save`)**: Skips Stage 1 and detailers in `0.00s` and saves the RAM-cached draft immediately.
   - **Mode 3 (`Polish & Save`)**: Skips Stage 1 in `0.00s` and runs **only** the `Zone 4-1..4-5` detailers and/or `Zone 5-1 / 5-2 SeedVR2` groups toggled ON in `[2-7]`.
   - **Mode 4 (`External Image`)**: Skips Stage 1 and polishes any image loaded in `[2-5] LoadImage`.

![Stage 1 Draft vs Stage 2 Detailer + SeedVR2 2K Proof](assets/showcase_1_preview_vs_polish.png)

3. **1.86x Faster Stage 1 + Clean 4-Zone Bus + SeedVR2 3B INT8 (1.0x / 2K)**
   - **Stage 1 Guidance Stack**: `PerturbedAttentionGuidance (2.0)` + `CFGZeroStar` + `SDXLStudioDetailDaemonPatcher` (`log-sigma` cosine schedule) at `dpmpp_2m_sde + karras · 28 steps · CFG 6.0` (`~12.5s` vs `~23.3s` 50-step baseline).
   - **Clean 4-Zone Bus (`#201~#205`)**: Feeds `#2 Power Lora` output directly to `Zone 4-1..4-5` so `PAG`, `DetailDaemon`, and `Zone 6` controls never contaminate selective `FaceDetailer` passes.
   - **Zone 5-1 (`SeedVR2 3B INT8`, `768/64` tiled) & Zone 5-2 (`2K Promote`)**: `5-1` performs 2K diffusion restoration + CIELAB color match and downscales to `1.0x` super-sampling (`~8.3s`); toggle `5-2` ON alongside `5-1` to keep full **2K (`1792×2304`)** output (safe fallback if `5-1` is OFF).
   - Built-in **SageAttention safe fallback** (`sage_fallback.py`) and **`SDXLStudioVRAMCleanup`** between passes.

4. **Optional Fooocus 4-in-1 Controls (Zone 6, Zero Overhead When OFF)**
   - **ImagePrompt** (`IP-Adapter Plus SDXL`): style, palette, and lighting transfer.
   - **FaceSwap** (`IP-Adapter Plus Face SDXL`): facial structure transfer.
   - **CPDS** (`SDXLFooocusCPDSPreprocessor` + Fooocus XL CPDS ControlNet): contrast-preserving grayscale structure & depth locking (e.g., cross-style photo-to-anime layout locking).
   - **PyraCanny** (`PyraCannyPreprocessor` + Stability AI Canny Control-LoRA): multi-scale edge locking.
   - Backed by lazy `SDXLStudioModelSwitch` and `SDXLStudioConditioningSwitch` nodes — disabled branches incur **0% runtime & VRAM overhead**.

![Optional Fooocus 4-in-1 Controls & V2.0 Engine Proof](assets/showcase_2_fooocus_controls.png)

---

## 1. Installation

### Option 1 — ComfyUI-Manager / Comfy Registry (1-Click, Recommended)
* **ComfyUI-Manager**: Search for **`SDXL Pro Studio`** (or click **`Install Missing Custom Nodes`** after dropping [`workflows/SDXL_Pro_Studio_v2.0.json`](workflows/SDXL_Pro_Studio_v2.0.json) onto ComfyUI).
* **Comfy CLI**:
  ```bash
  comfy node install sdxl-pro-studio
  ```

### Option 2 — Manual `git clone`
```bash
cd ComfyUI/custom_nodes
git clone https://github.com/kama0630-cmyk/ComfyUI-SDXL-Pro-Studio.git
cd ComfyUI-SDXL-Pro-Studio
pip install -r requirements.txt
```

### Required & Optional Community Node Packs
Install via **ComfyUI Manager** (`Install Missing Custom Nodes` resolves `cnr_id` links automatically):

| Custom Node Pack | Repository | Required? | Purpose in Workflow |
| :--- | :--- | :---: | :--- |
| **rgthree-comfy** | https://github.com/rgthree/rgthree-comfy | **Yes** | `Power Lora Loader`, `Fast Groups Bypasser`, `Context`, `Image Comparer` |
| **ComfyUI-Impact-Pack** + **Impact-Subpack** | https://github.com/ltdrdata/ComfyUI-Impact-Pack & https://github.com/ltdrdata/ComfyUI-Impact-Subpack | Optional *(Zone 4)* | `FaceDetailer`, `SAMLoader`, `UltralyticsDetectorProvider` |
| **ComfyUI-KJNodes** | https://github.com/kijai/ComfyUI-KJNodes | **Yes** | `PathchSageAttentionKJ` (with built-in safe fallback) |
| **ComfyUI-Easy-Use** | https://github.com/yolain/ComfyUI-Easy-Use | **Yes** | `easy cleanGpuUsed` VRAM cleanup between Stage 1 & Zone 4 |
| **ComfyUI-SeedVR2_VideoUpscaler** | https://github.com/numz/ComfyUI-SeedVR2_VideoUpscaler | Optional *(Zone 5)* | `SeedVR2Preprocess`, `SeedVR2Conditioning`, `SeedVR2PostProcessing` |
| **ComfyUI_IPAdapter_plus** | https://github.com/cubiq/ComfyUI_IPAdapter_plus | Optional *(Zone 6)* | `IPAdapterAdvanced`, `IPAdapterModelLoader` |
| **comfyui_controlnet_aux** | https://github.com/Fannovel16/comfyui_controlnet_aux | Optional *(Zone 6)* | `PyraCannyPreprocessor` |

Restart ComfyUI completely (and press `Ctrl + F5` in your browser tab to load `sdxl_studio_cockpit.js`), then drag and drop [`workflows/SDXL_Pro_Studio_v2.0.json`](workflows/SDXL_Pro_Studio_v2.0.json) onto the canvas.

---

## 2. Models & 1-Click / CLI Auto-Downloads

### 1-Click In-Canvas Auto-Download
All **14 loaders** in `SDXL_Pro_Studio_v2.0.json` embed `properties.models` metadata so ComfyUI offers 1-click model downloads automatically, or you can use the helper script from GitHub:

```bash
python download_optional_models.py --list
python download_optional_models.py --group detailers
python download_optional_models.py --group seedvr2
python download_optional_models.py --group fooocus
python download_optional_models.py --group all
```
*(Note: If installed via Comfy Registry, download `download_optional_models.py` directly from this GitHub repository — excluded from the Registry archive for offline security compliance.)*

| Zone | Model | Target Folder (`ComfyUI/models/...`) | Official Source |
| :---: | :--- | :--- | :--- |
| **Zone 1** | `sd_xl_base_1.0.safetensors` *(or any SDXL ckpt)* | `checkpoints/` | [Stability AI SDXL 1.0](https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/resolve/main/sd_xl_base_1.0.safetensors) |
| **Zone 1-6** | `sam_vit_b_01ec64.pth` | `sams/` | [Meta Segment Anything](https://dl.fbaipublicfiles.com/segment_anything/sam_vit_b_01ec64.pth) |
| **Zone 4-1** | `face_yolov8m.pt` | `ultralytics/bbox/` | [Bingsu/adetailer](https://huggingface.co/Bingsu/adetailer/resolve/main/face_yolov8m.pt) |
| **Zone 4-2** | `Eyeful_v2-Paired.pt` | `ultralytics/bbox/` | [ashllay/YOLO_Models](https://huggingface.co/ashllay/YOLO_Models/resolve/main/bbox/Eyeful_v2-Paired.pt) |
| **Zone 4-3** | `hand_yolov8s.pt` | `ultralytics/bbox/` | [Bingsu/adetailer](https://huggingface.co/Bingsu/adetailer/resolve/main/hand_yolov8s.pt) |
| **Zone 4-4** | `foot-yolov8x-v20.pt` | `ultralytics/bbox/` | [vladmandic/yolo-detailers](https://huggingface.co/vladmandic/yolo-detailers/resolve/main/foot-yolov8x-v20.pt) |
| **Zone 4-5** | Optional custom detector slot | `ultralytics/bbox/` | Select any installed detector in `[4-5a]` (bypassed by default) |
| **Zone 5-1** | `seedvr2_3b_int8_convrot.safetensors` | `diffusion_models/` | [Comfy-Org/SeedVR2](https://huggingface.co/Comfy-Org/SeedVR2/resolve/main/diffusion_models/seedvr2_3b_int8_convrot.safetensors) |
| **Zone 5-1** | `seedvr2_ema_vae_fp16.safetensors` | `vae/` | [Comfy-Org/SeedVR2](https://huggingface.co/Comfy-Org/SeedVR2/resolve/main/vae/seedvr2_ema_vae_fp16.safetensors) |
| **Zone 6** | `clip_vision_h.safetensors` | `clip_vision/` | [h94/IP-Adapter](https://huggingface.co/h94/IP-Adapter/resolve/main/models/image_encoder/model.safetensors) |
| **Zone 6-2** | `ip-adapter-plus_sdxl_vit-h.safetensors` | `ipadapter/` | [h94/IP-Adapter](https://huggingface.co/h94/IP-Adapter/resolve/main/sdxl_models/ip-adapter-plus_sdxl_vit-h.safetensors) |
| **Zone 6-3** | `ip-adapter-plus-face_sdxl_vit-h.safetensors` | `ipadapter/` | [h94/IP-Adapter](https://huggingface.co/h94/IP-Adapter/resolve/main/sdxl_models/ip-adapter-plus-face_sdxl_vit-h.safetensors) |
| **Zone 6-4** | `fooocus_xl_cpds_128.safetensors` | `controlnet/` | [lllyasviel/misc](https://huggingface.co/lllyasviel/misc/resolve/main/fooocus_xl_cpds_128.safetensors) |
| **Zone 6-5** | `control-lora-canny-rank128.safetensors` | `controlnet/` | [stabilityai/control-lora](https://huggingface.co/stabilityai/control-lora/resolve/main/control-LoRAs-rank128/control-lora-canny-rank128.safetensors) |

---

## 3. Included Custom Nodes (11 Nodes)

All nodes use independent `SDXLStudio*` / `SDXLFooocus*` class IDs so this pack installs cleanly alongside `Z-Image`, `FLUX`, `Wan22`, and `Krea2` studio packs:

* `SDXLStudioModeSwitch` — Lazy T2I / I2I / Inpaint router
* `SDXLStudioResolutionSelector` — 13 presets + custom size (native 4-channel SDXL latent)
* `SDXLStudioPreviewPolishSwitch` — 4-stage Fast Preview / Instant Save / Polish / External Image router
* `SDXLStudioFinalSaveGate` — Lazy output gate for `SaveImage` and A/B Comparer
* `SDXLStudioDetailDaemonPatcher` — SDXL log-sigma Detail Daemon curve patcher
* `SDXLStudioQualityMaster` — Soft blend, fabric sharpen, and optical sensor grain finisher
* `SDXLStudioVRAMCleanup` — Pass-through VRAM cleanup before SeedVR2
* `SDXLStudioOptionalRoute` — Bypass-safe optional branch router (`Zone 5-1` / `5-2`)
* `SDXLFooocusCPDSPreprocessor` — Fooocus CPDS structure preprocessor
* `SDXLStudioModelSwitch` — Lazy ON/OFF MODEL switch
* `SDXLStudioConditioningSwitch` — Lazy ON/OFF CONDITIONING switch

---

## 4. Credits & Attribution
Built upon open-source work from the ComfyUI and Fooocus communities:
* **ByteDance / Comfy-Org** (SeedVR2 3B INT8), **lllyasviel / Fooocus** (CPDS), **WeichenFan** (`CFGZeroStar`)
* **h94** (SDXL IP-Adapter & CLIP Vision), **Stability AI** (SDXL & Canny Control-LoRA)
* **cubiq** (`ComfyUI_IPAdapter_plus`), **Fannovel16** (`comfyui_controlnet_aux`), **rgthree** (`rgthree-comfy`), **ltdrdata** (`ComfyUI-Impact-Pack`), **kijai** (`ComfyUI-KJNodes`), **yolain** (`ComfyUI-Easy-Use`), **numz** (`ComfyUI-SeedVR2_VideoUpscaler`), **Bingsu**, **Meta** (SAM)

## License
MIT License — see [LICENSE](LICENSE).

---

## Official Gallery & Community - Kama Pro Studio
> 🏛️ **Official 2K Artbook Gallery:** Browse and download 2K visual artbooks and wallpapers directly at [**kama0630-cmyk.github.io**](https://kama0630-cmyk.github.io/)
>
> 📣 **Follow Updates:** [**@kamaprostudio**](https://x.com/kamaprostudio) on X · [Instagram](https://www.instagram.com/kamaprostudio) · [Pinterest](https://www.pinterest.com/kamaprostudio)  
> ☕ **Optional Support:** If these open-source workflows save you time, you can optionally support the studio at [**ko-fi.com/kamaprostudio**](https://ko-fi.com/kamaprostudio).
