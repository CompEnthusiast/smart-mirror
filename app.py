import cv2, sys, time
from PyQt5.QtWidgets import QApplication, QLabel, QWidget, QVBoxLayout
from PyQt5.QtCore import QTimer
from PyQt5.QtGui import QPixmap, QImage
from modules.emotion import detect_emotion
from modules.Quote import get_quote
from modules.music import get_song_for_emotion, play_song_youtube
from modules.wheather import get_weather

class SmartMirror(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Smart Mirror")
        self.setStyleSheet("background-color: black; color: white; font-size: 22px;")
        
        # UI Labels
        self.video_label = QLabel()
        self.emotion_label = QLabel("Detecting...")
        self.quote_label = QLabel("")
        self.weather_label = QLabel(get_weather())
        
        layout = QVBoxLayout()
        layout.addWidget(self.video_label)
        layout.addWidget(self.emotion_label)
        layout.addWidget(self.quote_label)
        layout.addWidget(self.weather_label)
        self.setLayout(layout)

        # Camera
        self.cap = cv2.VideoCapture(0)
        
        # Timer for updates
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_frame)
        self.timer.start(100)

        self.last_emotion = None  # to avoid replaying music too often

    def update_frame(self):
        ret, frame = self.cap.read()
        if not ret: 
            return

        # Detect emotion
        emotion = detect_emotion(frame)
        self.emotion_label.setText(f"Emotion: {emotion}")
        
        # Show quote + play music only if emotion changed
        if emotion and emotion != self.last_emotion:
            self.quote_label.setText(get_quote())
            song, duration = get_song_for_emotion(emotion)
            play_song_youtube(song, duration)
            self.last_emotion = emotion

        # Convert OpenCV frame to Qt
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        h, w, ch = rgb_frame.shape
        bytes_per_line = ch * w
        qt_image = QImage(rgb_frame.data, w, h, bytes_per_line, QImage.Format_RGB888)
        self.video_label.setPixmap(QPixmap.fromImage(qt_image))

    def closeEvent(self, event):
        self.cap.release()  
        cv2.destroyAllWindows()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    mirror = SmartMirror()
    mirror.showFullScreen()
    sys.exit(app.exec_())
