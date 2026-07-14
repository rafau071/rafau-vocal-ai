import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QFileDialog, QLabel
from app import separate_audio

class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Vocal Remover – Windows")
        self.setGeometry(300, 200, 400, 200)

        self.label = QLabel("Wybierz plik MP3/WAV do rozdzielenia", self)
        self.label.move(20, 20)

        self.button = QPushButton("Wybierz plik", self)
        self.button.move(20, 60)
        self.button.clicked.connect(self.open_file)

        self.status = QLabel("", self)
        self.status.move(20, 120)

    def open_file(self):
        file, _ = QFileDialog.getOpenFileName(self, "Wybierz plik", "", "Audio Files (*.mp3 *.wav)")
        if file:
            self.status.setText("Przetwarzanie…")
            vocals, instrumental = separate_audio(file)
            self.status.setText(f"Gotowe!\nWokal: {vocals}\nInstrumental: {instrumental}")

app = QApplication(sys.argv)
window = Window()
window.show()
sys.exit(app.exec_())
