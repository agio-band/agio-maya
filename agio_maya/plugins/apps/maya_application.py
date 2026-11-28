import os
from pathlib import Path

from agio.core.plugins import base_app_launcher_plugin as bp


class MayaApplicationPlugin(bp.DccApplicationPlugin):
    """Main Maya application plugin"""
    name = 'maya_app'
    app_name = 'maya'
    app_mode = 'default'
    app_groups = {'maya'}
    app_icon = 'maya/icons/maya.png'
    app_executable_file = 'bin/maya'


    def add_plugin_path(self, path):
        # MAYA_PLUG_IN_PATH
        # MAYA_MODULE_PATH
        # MAYA_SCRIPT_PATH
        # XBMLANGPATH
        ...

    def get_launch_envs(self, envs: dict = None):
        import agio_maya
        py_paths = (envs or {}).get('PYTHONPATH', '')
        lib_dir = Path(agio_maya.__file__).parent.joinpath('maya_path').as_posix()
        py_path = os.pathsep.join([x for x in [lib_dir, *py_paths.split(os.pathsep)] if x.strip()])
        return {
            'MAYA_NO_HOME': '1',
            # ADPClientService (Autodesk telemetry) outlives the app process:
            # the console supervisor waits for the whole descendant tree,
            # so the app console would hang for ~a minute after exit
            # (and holds open if the orphan exits with a non-zero code)
            'MAYA_DISABLE_CIP': '1',
            'PYTHONPATH': py_path,
        }


class MayaApplicationShellPlugin(MayaApplicationPlugin):
    name = 'maya_python_app'
    app_mode = 'python'
    app_mode_label = 'MayaPy Shell'
    app_icon = 'core/icons/python.png'
    app_executable_file = 'bin/mayapy'
    console_required = True

