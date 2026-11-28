from pathlib import Path
print('MAYA CALLBACKS '*10)
from agio.apps.launcher import AApplicationLauncher
from agio.core.events import subscribe, AEvent


@subscribe('agio_core.application.before_start')
def on_before_houdini_started(event: AEvent):
    maya_path = Path(__file__).joinpath('../../maya_path').resolve()
    if maya_path.exists():
        app: AApplicationLauncher = event.payload['app']
        app.ctx.prepend_env_path('PYTHONPATH', str(maya_path))


