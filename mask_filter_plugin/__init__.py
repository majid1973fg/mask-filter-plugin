# __init__.py

def classFactory(iface):
    """
    Load MaskFilter plugin class from file mask_filter_plugin.py.

    :param iface: A QGIS interface instance.
    :type iface: QgsInterface
    """
    from .mask_filter_plugin import MaskFilterPlugin
    return MaskFilterPlugin(iface)
