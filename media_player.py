from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput
from PySide6.QtMultimediaWidgets import QVideoWidget
from PySide6.QtCore import QUrl

class MediaPlayer(QMediaPlayer):
    def __init__(self, parent=None):
        super().__init__(parent)
        
        # Video Widget oluştur
        self.video_widget = QVideoWidget(parent)
        self.setVideoOutput(self.video_widget)

        # Ses çıkışı ayarları
        self.audio_output = QAudioOutput()
        self.setAudioOutput(self.audio_output)

    def set_media(self, url: str):
        """Medya dosyasını ayarlar ve video oynatıcıyı başlatır."""
        media_content = QUrl.fromLocalFile(url)
        self.setSource(media_content)
        self.play()  # This calls the corrected play method below

    def set_volume(self, volume: int):
        """Ses seviyesini ayarlar (0-100 arası)."""
        self.audio_output.setVolume(volume / 100.0)

    def play(self):
        """Videoyu oynatır."""
        super().play()  # This correctly calls the parent class's play method

    def pause(self):
        """Videoyu durdurur."""
        super().pause()  # This correctly calls the parent class's pause method

    def restart(self):
        """Videoyu baştan başlatır."""
        self.stop()
        self.play()

    def loop(self, enable: bool):
        """Videoyu döngüye alır."""
        self.setLoops(QMediaPlayer.Infinite if enable else 1)

    #TODO
    def forward_video(self, num=10):
        position = self.position()
        duration = self.duration()
        new_position = min(position + num*100, duration)  # 10 saniye ileri sar
        self.setPosition(new_position)

    def rewind_video(self, num=10):

        position = self.position()
        new_position = max(position - num*100, 0)  # 10 saniye geri sar
        self.setPosition(new_position)