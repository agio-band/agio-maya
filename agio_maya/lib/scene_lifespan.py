import maya.OpenMaya as om
from agio.core.events import emit, subscribe, AEvent


def file_check_callback(ret_code, file_object, event_name):
    path = file_object.rawFullName()

    event = emit(event_name, payload={'path': path})
    new_path = event.payload['path']
    if path != new_path:
        print("Remapping path {} to {}".format(path, new_path))
        file_object.setRawFullName(new_path)
    om.MScriptUtil.setBool(ret_code, True)


def file_callback(ret_code,  event_name):
    try:
        emit(event_name)
    except Exception as e:
        return om.MScriptUtil.setBool(ret_code, False)
    else:
        return om.MScriptUtil.setBool(ret_code, True)


def scene_callback(event_name):
    emit(event_name)


def string_array_callback(string_list, event_name):
    # TODO
    print(string_list)


def install_file_callback():
    # https://download.autodesk.com/us/maya/2009help/api/class_m_scene_message.html#a6bf4288015fa7dab2d2074c3a49f936

    ### MAYA APP ####

    # kMayaInitialized
    om.MSceneMessage.addCallback(om.MSceneMessage.kMayaInitialized, scene_callback, 'core.app.started')
    # kMayaExiting
    om.MSceneMessage.addCallback(om.MSceneMessage.kMayaExiting, scene_callback, 'core.app.before_exit')

    ### SCENE ####

    # # kBeforeNew
    # om.MSceneMessage.addCallback(om.MSceneMessage.kBeforeNew, scene_callback, 'core.app.file_before_new')
    # kBeforeNewCheck
    om.MSceneMessage.addCheckCallback(om.MSceneMessage.kBeforeNewCheck, file_callback, 'core.app.file_before_new')
    # kAfterNew
    om.MSceneMessage.addCallback(om.MSceneMessage.kAfterNew, scene_callback, 'core.app.file_new')
    # kSceneUpdate
    # ???
    # kBeforeOpenCheck
    om.MSceneMessage.addCheckCallback(om.MSceneMessage.kBeforeOpenCheck, file_callback, 'core.app.file_before_open')
    # AfterOpen
    om.MSceneMessage.addCallback(om.MSceneMessage.kAfterOpen, scene_callback, 'core.app.file_opened')
    # BeforeSave
    om.MSceneMessage.addCheckCallback(om.MSceneMessage.kBeforeSaveCheck, file_callback, 'core.app.file_before_save')
    # kAfterSave
    om.MSceneMessage.addCallback(om.MSceneMessage.kAfterSave, scene_callback, 'core.app.file_saved')

    ### REFERENCES ####

    # kBeforeRemoveReference
    om.MSceneMessage.addCallback(om.MSceneMessage.kBeforeRemoveReference, scene_callback, 'core.app.reference_before_remove')
    # kAfterRemoveReference
    om.MSceneMessage.addCallback(om.MSceneMessage.kAfterRemoveReference, scene_callback, 'core.app.reference_removed')
    # kBeforeReferenceCheck
    # om.MSceneMessage.addCheckFileCallback(om.MSceneMessage.kBeforeReferenceCheck, file_check_callback, 'core.app.reference_before_load')
    # kBeforeLoadReferenceCheck
    om.MSceneMessage.addCheckFileCallback(om.MSceneMessage.kBeforeLoadReferenceCheck, file_check_callback, 'core.app.reference_before_load')

    ### EXTERNAL FILES ###
    # kBeforeImportCheck
    om.MSceneMessage.addCheckFileCallback(om.MSceneMessage.kBeforeImportCheck, file_check_callback, 'core.app.file_before_import')
    # kBeforeExportCheck
    om.MSceneMessage.addCheckFileCallback(om.MSceneMessage.kBeforeExportCheck, file_check_callback, 'core.app.file_before_export')
    # kBeforeImport
    # om.MSceneMessage.addCheckFileCallback(om.MSceneMessage.kBeforeImport, file_check_callback, 'core.app.file_before_import')
    # AfterImport
    # om.MSceneMessage.addCheckFileCallback(om.MSceneMessage.kAfterImport, file_check_callback, 'core.app.file_after_import')

    ### PLUGINS ###

    # kBeforePluginLoad - path to plug-in file
    om.MSceneMessage.addStringArrayCallback(om.MSceneMessage.kBeforePluginLoad, string_array_callback, 'core.app.plugin_before_load')
    # kAfterPluginLoad - path to plug-in file, name of plug-in
    om.MSceneMessage.addStringArrayCallback(om.MSceneMessage.kAfterPluginLoad, string_array_callback, 'core.app.plugin_loaded')
    # kBeforePluginUnload - name of plug-in
    om.MSceneMessage.addStringArrayCallback(om.MSceneMessage.kBeforePluginUnload, string_array_callback, 'core.app.plugin_before_unload')
    # kAfterPluginUnload - name of plug-in, path to plug-in file
    om.MSceneMessage.addStringArrayCallback(om.MSceneMessage.kAfterPluginUnload, string_array_callback, 'core.app.plugin_unloaded')

    # ???????????
    # kBeforeNewCheck

@subscribe('core.app.*')
def on_event(event: AEvent):
    print(event.name)
