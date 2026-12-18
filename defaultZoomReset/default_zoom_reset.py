"""Reset the default zoom to 100% instead of fit-to-page

A little bit of trickery needs to be taken care of due to high-dpi support
"""

# See which Krita (5 or 6) we're dealing with
try:
    from PyQt6.QtCore import QTimer
except ImportError:
    from PyQt5.QtCore import QTimer


from krita import Extension, Krita

TARGET_ZOOM = 1.0   # use different values if you prefer (i.e. 0.5 -> 50%)
TOLERANCE = 1e-3    # don't touch this, we need this for sanity checks
RETRY_DELAYS_MS = (0, 50, 150, 400) # in case the plugin is faster than Krita

DEBUG = False   # set to true and start Krita from a terminal to see logs


def _log(msg):
    if DEBUG:
        print(f"[defaultZoomReset] {msg}", flush=True)


def _effective_zoom(view):
    canvas = view.canvas()
    doc = view.document()
    if canvas is None or doc is None:
        return None
    ppi = doc.resolution() or 72    # blame KOffice for this
    return canvas.zoomLevel() * 72.0 / ppi


def _find_views(file_name):
    if file_name:
        matches = []
        for v in Krita.instance().views():
            doc = v.document()
            if doc is not None and doc.fileName() == file_name:
                matches.append(v)
        if matches:
            return matches
    window = Krita.instance().activeWindow()
    view = window.activeView() if window else None
    return [view] if view is not None else []


def _apply(file_name, delay):
    try:
        views = _find_views(file_name)
        if not views:
            _log(f"{delay} ms: no view found for {file_name or '<unsaved>'}")
            return
        for view in views:
            current = _effective_zoom(view)
            if current is None:
                _log(f"{delay} ms: view has no canvas/document, skipping")
                continue
            if abs(current - TARGET_ZOOM) <= TOLERANCE:
                _log(f"{delay} ms: already at {current:.3f}, nothing to do")
                continue
            _log(f"{delay} ms: zoom is {current:.3f}, setting {TARGET_ZOOM}")
            view.canvas().setZoomLevel(TARGET_ZOOM)
    except (RuntimeError, AttributeError):
        # in case the view is terminated before the timer fired
        _log(f"{delay} ms: view was closed, skipping")
    except Exception as exc:
        _log(f"{delay} ms: error: {exc!r}")


class DefaultZoomReset(Extension):
    def __init__(self, parent):
        super().__init__(parent)

    def setup(self):
        notifier = Krita.instance().notifier()
        notifier.setActive(True)
        notifier.viewCreated.connect(self._on_view_created)
        _log("plugin loaded, listening for views")

    def createActions(self, window):
        pass

    def _on_view_created(self, view=None):
        file_name = ""
        try:
            doc = view.document() if view is not None else None
            file_name = doc.fileName() if doc is not None else ""
        except RuntimeError:
            pass
        _log(f"new view for {file_name or '<unsaved document>'}, scheduling checks")
        for delay in RETRY_DELAYS_MS:
            QTimer.singleShot(delay, lambda f=file_name, d=delay: _apply(f, d))
