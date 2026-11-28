class TrackItem(MDBoxLayout):
    """Элемент списка треков для RecycleView."""
    
    track_id = NumericProperty(None, allownone=True)
    title = StringProperty("")
    subtitle = StringProperty("")
    duration = StringProperty("")

    def __init__(self, **kwargs):
        super().__init__(
            orientation="horizontal",
            size_hint_y=None,
            height=dp(64),
            padding=dp(8),
            spacing=dp(8),
            **kwargs
        )
        self.title_label = Label(
            halign="left",
            valign="middle",
            font_size="14sp",
            color=(1, 1, 1, 1),
        )
        self.subtitle_label = Label(
            halign="left",
            valign="middle",
            font_size="11sp",
            color=(0.7, 0.7, 0.7, 1),
        )
        text_box = MDBoxLayout(orientation="vertical", spacing=dp(2))
        text_box.add_widget(self.title_label)
        text_box.add_widget(self.subtitle_label)
        self.add_widget(text_box)

        self.duration_label = Label(
            halign="right",
            valign="middle",
            font_size="12sp",
            color=(0.6, 0.6, 0.6, 1),
            size_hint_x=None,
            width=dp(50),
        )
        self.add_widget(self.duration_label)

        self.bind(title=lambda inst, val: setattr(self.title_label, 'text', val))
        self.bind(subtitle=lambda inst, val: setattr(self.subtitle_label, 'text', val))
        self.bind(duration=lambda inst, val: setattr(self.duration_label, 'text', val))

    def on_touch_down(self, touch):
        """Обработка нажатия на строку."""
        if self.collide_point(*touch.pos) and self.track_id is not None:
            # Получаем приложение через глобальный метод
            app = MDApp.get_running_app()
            if app:
                app.play_track(self.track_id)
            return True
        return super().on_touch_down(touch)
