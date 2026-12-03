from .fooocus_controls import (
    SDXLFooocusCPDSPreprocessor,
    SDXLStudioConditioningSwitch,
    SDXLStudioModelSwitch,
)
from .sage_fallback import ensure_sageattention_safe_fallback
from .studio_controllers import (
    SDXLStudioDetailDaemonPatcher,
    SDXLStudioFinalSaveGate,
    SDXLStudioModeSwitch,
    SDXLStudioPreviewPolishSwitch,
    SDXLStudioQualityMaster,
    SDXLStudioResolutionSelector,
)

try:
    ensure_sageattention_safe_fallback()
except Exception:
    pass

NODE_CLASS_MAPPINGS = {
    "SDXLStudioModeSwitch": SDXLStudioModeSwitch,
    "SDXLStudioResolutionSelector": SDXLStudioResolutionSelector,
    "SDXLStudioPreviewPolishSwitch": SDXLStudioPreviewPolishSwitch,
    "SDXLStudioFinalSaveGate": SDXLStudioFinalSaveGate,
    "SDXLStudioDetailDaemonPatcher": SDXLStudioDetailDaemonPatcher,
    "SDXLStudioQualityMaster": SDXLStudioQualityMaster,
    "SDXLFooocusCPDSPreprocessor": SDXLFooocusCPDSPreprocessor,
    "SDXLStudioModelSwitch": SDXLStudioModelSwitch,
    "SDXLStudioConditioningSwitch": SDXLStudioConditioningSwitch,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "SDXLStudioModeSwitch": "SDXL Studio Mode Switch (T2I / I2I / Inpaint)",
    "SDXLStudioResolutionSelector": "SDXL Studio Resolution Preset Selector",
    "SDXLStudioPreviewPolishSwitch": "SDXL Studio 4-Stage Preview & Polish Switch",
    "SDXLStudioFinalSaveGate": "SDXL Studio Smart Final Save Gate",
    "SDXLStudioDetailDaemonPatcher": "SDXL Studio Detail Daemon Patcher",
    "SDXLStudioQualityMaster": "SDXL Studio Quality Master Finisher",
    "SDXLFooocusCPDSPreprocessor": "SDXL Fooocus CPDS Structure Preprocessor",
    "SDXLStudioModelSwitch": "SDXL Studio Model Switch (ON / OFF)",
    "SDXLStudioConditioningSwitch": "SDXL Studio Conditioning Switch (ON / OFF)",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
