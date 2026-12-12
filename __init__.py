"""Character-only exposure holds for ComfyUI."""
from .exposure import CharacterExposure

NODE_CLASS_MAPPINGS = {"DramaCharacterOnTwos": CharacterExposure}
NODE_DISPLAY_NAME_MAPPINGS = {"DramaCharacterOnTwos": "Drama / Character on twos (clean plate)"}
