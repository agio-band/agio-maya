import os
import sys

exe_name = os.path.basename(sys.executable).lower()
if "mayapy" in exe_name and not os.environ.get("MAYA_SKIP_STANDALONE_INIT"):
    try:
        import maya.standalone
        maya.standalone.initialize(name="python")
    except Exception:
        pass