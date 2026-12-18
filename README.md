# Default-Zoom-Reset-for-Krita
A Krita plugin to set the default zoom level to 100% instead of fit-to-page

## Why
I was so sick of Krita always using fit-to-page for all opened files by default and apparently there's not even a setting to change that (https://bugs.kde.org/show_bug.cgi?id=424748) so I made a plugin.

## What
By default Krita will use fit-to-page to determine the "correct" zoom level for a newly opened document. This is fine if you're working with large drawings, but if you open files that are a few hundred pixels in width and height, the image will be zoomed in to a 4 digit level, making it appear super pixelated. This plugin stops Krita from being a dumdum.

## Install
Clone the repo and move the entire "defaultZoomReset" directory and the "defaultZoomReset.desktop" file into your installation's "pykrita" directory. If you don't know where that is, open Krita, then go Settings -> Manage Resources -> Open Resource Folder. If pykrita doesn't exist, you can safely create a new directory with that name.

After installation, open Krita, then go to Settings -> Configure Krita, choose "Python Plugin Manager" in the sidebar and look for "Open Documents at 100% Zoom". Tick the box, hit OK and open a new document. Krita should not be zoomed in to the max anymore.
