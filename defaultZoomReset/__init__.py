from krita import Krita

from .default_zoom_reset import DefaultZoomReset

Krita.instance().addExtension(DefaultZoomReset(Krita.instance()))
