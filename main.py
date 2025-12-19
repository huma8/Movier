import sys
import os

from PySide6.QtWidgets import QMainWindow, QApplication, QVBoxLayout, QMessageBox, QFileDialog
from PySide6.QtCore import Qt, QTimer

from player_ui import Ui_MainWindow
from media_player import MediaPlayer  # VideoWidget sınıfını içe aktar

class MainWindow(QMainWindow):
    def __init__(self):
        super(MainWindow, self).__init__()

        self.program = Ui_MainWindow()
        self.program.setupUi(self)

        # VideoWidget'ı oluştur ve VideoPlayerFrame'e ekle
        self.media_player = MediaPlayer(self.program.VideoPlayerFrame)
        self.media_player.set_media('intro.mp4')

        # VideoWidget'ı layout'a ekle
        layout = QVBoxLayout()
        layout.addWidget(self.media_player.video_widget)
        self.program.VideoPlayerFrame.setLayout(layout)

        # Timer
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_video_slider)

        # UI ACTIONS----------------------------------------------
        self.menu_controls()
        self.controls()

        # Zamanlayıcıyı başlat
        self.timer.start(1000)

    def menu_controls(self):
        self.program.actionExit.triggered.connect(self.exit_act)
        self.program.actionOpen.triggered.connect(self.open_file_act)

    def exit_act(self):
        # Uygulamayı kapatma işlemi
        reply = QMessageBox.question(None, 'Exit', 'Are you sure you want to exit?', QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if reply == QMessageBox.Yes:
            sys.exit()

    def open_file_act(self):
        # Sadece video dosyalarını seçmek için filtreler
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Bir video dosyası seçin",
            "",
            "Video Files (*.mp4 *.mkv *.avi *.mov *.flv *.wmv)"
        )
        
        if file_path:
            # Geçerli bir dosya seçildiyse
            self.program.ProgramLabel.setText(f"Loaded Video: {os.path.basename(file_path)}")
            self.media_player.set_media(file_path)
        else:
            # Dosya seçilmediyse uyarı ver
            self.program.ProgramLabel.setText("No file selected. Please choose a valid video file.")

    def controls(self):
        # Oynatma ve durdurma butonlarını oluştur
        play_button = self.program.StartButton
        play_button.clicked.connect(self.media_player.play)
        
        pause_button = self.program.PauseButton
        pause_button.clicked.connect(self.media_player.pause)

        restart_button = self.program.RestartButton
        restart_button.clicked.connect(self.media_player.restart)

        rewind_button = self.program.RewindButton
        rewind_button.clicked.connect(self.media_player.rewind_video)

        loop_button = self.program.RepeatButton
        loop_button.clicked.connect(self.toggle_loop)

        fullscreen_button = self.program.FullscreenButton
        fullscreen_button.clicked.connect(self.toggle_fullscreen)

        settings_button = self.program.SettingsButton
        settings_button.clicked.connect(self.show_settings)

        volume_slider = self.program.VolumeSlider
        volume_slider.valueChanged.connect(self.change_volume)
        self.volume_slider_settings(volume_slider)

        self.video_slider = self.program.VideoSlider
        self.video_slider.setRange(0, 0)
        self.video_slider.sliderMoved.connect(self.video_set_position)

        

    def update_video_slider(self):
        self.video_slider.setValue(self.media_player.position())
        self.video_slider.setRange(0, self.media_player.duration())

    def video_set_position(self, position):
        self.media_player.setPosition(position)
        self.media_player.play()

    def volume_slider_settings(self, slider):
        slider.setRange(0, 100)
        slider.setValue(50)  # Varsayılan ses seviyesi
        slider.setToolTip("Adjust Volume")

    def change_volume(self, value: int):
        """Ses seviyesini slider'a göre ayarlar."""
        self.media_player.set_volume(value)

    def toggle_loop(self):
        """Döngü seçeneğini açar veya kapatır."""
        loop_button = self.program.RepeatButton
        if loop_button.isChecked():
            self.media_player.loop(True)
        else:
            self.media_player.loop(False)

    def toggle_fullscreen(self):
        if self.windowState() & Qt.WindowFullScreen:
            # Tam ekran modundan çık
            self.setWindowState(self.windowState() & ~Qt.WindowFullScreen)
        else:
            # Tam ekran moduna geç
            self.setWindowState(self.windowState() | Qt.WindowFullScreen)

    def keyPressEvent(self, event):
        """Klavyeden gelen olayları yakalar."""
        if event.key() == Qt.Key_Escape and self.windowState() & Qt.WindowFullScreen:
            # Esc tuşuna basıldığında tam ekrandan çık
            self.toggle_fullscreen()
        else:
            # Diğer tuşlara basıldığında üst sınıfın fonksiyonunu çağır
            super(MainWindow, self).keyPressEvent(event)

    def show_settings(self):
        # Ayarlar penceresi açılabilir veya ayarlar işlevi burada tanımlanabilir
        QMessageBox.information(None, "Settings", "Settings window or dialog goes here.")



if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
