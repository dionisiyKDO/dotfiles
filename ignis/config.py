from settings import wallpaper_path
import datetime
import os

from ignis.services.hyprland import HyprlandService
from ignis.services.wallpaper import WallpaperService
from ignis.options import options
from ignis.widgets import Widget
from ignis.utils import Utils
from ignis.app import IgnisApp

app = IgnisApp.get_default()
app.apply_css(os.path.expanduser("~/.config/ignis/style.css"))
hyprland = HyprlandService.get_default()
wallpaper = WallpaperService.get_default()
options.wallpaper.set_wallpaper_path(wallpaper_path)

class Bar(Widget.Window):
    __gtype_name__ = "HorizontalBar"  # Widget's display name in the GTK inspector.

    def __init__(self, monitor_id: int):
        self.active_window_class = hyprland.active_window.class_name
        self.active_window_title = hyprland.active_window.title
        
        super().__init__(
            namespace=f"ignis_bar_{monitor_id}",
            monitor=monitor_id,
            anchor=["left", "top", "right"],
            exclusivity='exclusive', # reserve space for this element
            child=Widget.CenterBox(
                css_classes=["bar"],
                start_widget=self.left(),
                # center_widget=self.center(),
                end_widget=self.right(),
            ),
        )

    def left (self) -> Widget.Box:
        title_label = Widget.Label(css_classes=['title_label'], label=hyprland.active_window.bind('class_name'))
        separ_label = Widget.Label(css_classes=['separ_label'], label=': ')
        class_label = Widget.Label(css_classes=['class_label'], label=hyprland.active_window.bind('title'))
        
        return Widget.Box(
            css_classes=['left_box'],
            spacing=2,
            child=[
                title_label,
                separ_label,
                class_label
            ], 
        )

    def update_label(self, clock_label: Widget.Label) -> None:
        text = datetime.datetime.now().strftime("%H:%M:%S - %d %a")
        clock_label.set_label(text)
        
    def right (self) -> Widget.Box:
        clock_label = Widget.Label(css_classes=['clock_label'])
        keymap_label = Widget.Label(css_classes=['keymap_label'], label=hyprland.main_keyboard.bind('active_keymap'))
        
        Utils.Poll(1000, lambda x: self.update_label(clock_label))
        
        return Widget.Box(
            css_classes=['right_box'],
            spacing=10,
            child=[
                keymap_label,
                clock_label
            ], 
        )
    

Bar(0)
Bar(1)
