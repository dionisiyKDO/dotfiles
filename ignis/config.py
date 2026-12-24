from settings import wallpaper_path
import datetime
import os

from ignis.services.audio import AudioService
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

audio = AudioService.get_default()

class VolumeSlider(Widget.Window):
    __gtype_name__ = "VolumeSlider" 

    def __init__(self, monitor_id: int):
        
        super().__init__(
            namespace=f"volume_slider_{monitor_id}",
            monitor=monitor_id,
            anchor=["right", 'top', "bottom"],
            exclusivity='normal', 
            child=Widget.Box(
                css_classes=["bar"],
                child=self.speaker_slider()
            ),
        )

    def speaker_slider(self) -> Widget.Scale:
        return Widget.Scale(
            min=0,
            max=150,
            step=5,
            value=audio.speaker.bind("volume"),
            on_change=lambda x: audio.speaker.set_volume(x.value),
            css_classes=["volume-slider"],
        )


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
        reseve_height = Widget.Label(css_classes=['title_label', 'hide'], label='私') # workaround reserve height for jp kana which changes height dynamically when appearing 
        title_label = Widget.Label(css_classes=['title_label'], label=hyprland.active_window.bind('class_name'))
        separ_label = Widget.Label(css_classes=['separ_label'], label=': ')
        class_label = Widget.Label(css_classes=['class_label'], label=hyprland.active_window.bind('title'))
        
        return Widget.Box(
            css_classes=['left_box'],
            spacing=2,
            child=[
                title_label,
                separ_label,
                class_label,
                
                reseve_height,
            ], 
        )

    def update_label(self, clock_label: Widget.Label) -> None:
        text = datetime.datetime.now().strftime("%H:%M:%S - %d %a")
        clock_label.set_label(text)
       
    def speaker_slider(self) -> Widget.Scale:
        return Widget.Scale(
            min=0,
            max=150,
            step=5,
            value=audio.speaker.bind("volume"),
            on_change=lambda x: audio.speaker.set_volume(x.value),
            css_classes=["volume-slider"],  # we will customize style in style.css
        ) 
    
    def right (self) -> Widget.Box:
        clock_label = Widget.Label(css_classes=['clock_label'])
        keymap_label = Widget.Label(css_classes=['keymap_label'], label=hyprland.main_keyboard.bind('active_keymap'))
        
        speaker_slider = self.speaker_slider()
        
        Utils.Poll(1000, lambda x: self.update_label(clock_label))
        
        return Widget.Box(
            css_classes=['right_box'],
            spacing=10,
            child=[
                speaker_slider,
                keymap_label,
                clock_label,
            ], 
        )


Bar(0)
Bar(1)

# VolumeSlider(0)