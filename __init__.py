
from .diffueraser_node import *


# Floyo: these nodes are blocked on Floyo, so they are left out of this pack's node list.
_FLOYO_DISABLED_NODES = (
    "DiffuEraser_Loader",
)
for _floyo_mappings in (globals().get("NODE_CLASS_MAPPINGS"), globals().get("NODE_DISPLAY_NAME_MAPPINGS")):
    if isinstance(_floyo_mappings, dict):
        for _floyo_node in _FLOYO_DISABLED_NODES:
            _floyo_mappings.pop(_floyo_node, None)
