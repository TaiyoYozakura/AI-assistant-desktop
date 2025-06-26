# import sys
# from PyQt6.QtWidgets import (QApplication, QMainWindow, QLabel, QVBoxLayout, QWidget,
#                              QPushButton, QLineEdit, QFrame)
# from PyQt6.QtCore import Qt, QPropertyAnimation, QEasingCurve
# from PyQt6.QtGui import QColor, QPainter, QLinearGradient, QFont

# class FuturisticButton(QPushButton):
#     def __init__(self, text, parent=None):
#         super().__init__(text, parent)
#         self.setFixedHeight(40)
#         self.setCursor(Qt.CursorShape.PointingHandCursor)
#         self.setStyleSheet("""
#             QPushButton {
#                 background-color: #2C3E50;
#                 border: 2px solid #3498DB;
#                 border-radius: 20px;
#                 color: #FFFFFF;
#                 font-size: 14px;
#                 font-weight: bold;
#             }
#             QPushButton:hover {
#                 background-color: #3498DB;
#                 border: 2px solid #2980B9;
#             }
#         """)

# class FuturisticFrame(QFrame):
#     def __init__(self, parent=None):
#         super().__init__(parent)
#         self.setStyleSheet("""
#             QFrame {
#                 background-color: #1A1A1A;
#                 border: 2px solid #3498DB;
#                 border-radius: 15px;
#             }
#         """)

# class JarvisGUI(QMainWindow):
#     def __init__(self):
#         super().__init__()
#         self.initUI()

#     def initUI(self):
#         # --- Window Settings ---
#         self.setWindowTitle("J.A.R.V.I.S")
#         self.setGeometry(100, 100, 1000, 700)
#         self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
#         self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

#         # --- Main Widget and Layout ---
#         self.central_widget = QWidget()
#         self.setCentralWidget(self.central_widget)
#         self.layout = QVBoxLayout(self.central_widget)
#         self.layout.setContentsMargins(20, 20, 20, 20)

#         # --- Main Container ---
#         self.container = FuturisticFrame()
#         container_layout = QVBoxLayout(self.container)
#         container_layout.setContentsMargins(20, 20, 20, 20)
#         container_layout.setSpacing(20)

#         # --- Header ---
#         header = QLabel("J.A.R.V.I.S")
#         header.setStyleSheet("""
#             QLabel {
#                 color: #3498DB;
#                 font-size: 36px;
#                 font-weight: bold;
#                 font-family: 'Segoe UI';
#             }
#         """)
#         header.setAlignment(Qt.AlignmentFlag.AlignCenter)
#         container_layout.addWidget(header)

#         # --- Status Display ---
#         self.status_frame = FuturisticFrame()
#         status_layout = QVBoxLayout(self.status_frame)
#         self.status_label = QLabel("System Online")
#         self.status_label.setStyleSheet("""
#             QLabel {
#                 color: #2ECC71;
#                 font-size: 18px;
#                 font-weight: bold;
#             }
#         """)
#         self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
#         status_layout.addWidget(self.status_label)
#         container_layout.addWidget(self.status_frame)

#         # --- Input Area ---
#         self.input_frame = FuturisticFrame()
#         input_layout = QVBoxLayout(self.input_frame)
#         self.input_field = QLineEdit()
#         self.input_field.setPlaceholderText("Enter your command...")
#         self.input_field.setStyleSheet("""
#             QLineEdit {
#                 background-color: #2C3E50;
#                 border: 2px solid #3498DB;
#                 border-radius: 10px;
#                 color: #FFFFFF;
#                 font-size: 16px;
#                 padding: 10px;
#                 margin: 10px;
#             }
#             QLineEdit:focus {
#                 border: 2px solid #2ECC71;
#             }
#         """)
#         input_layout.addWidget(self.input_field)
#         container_layout.addWidget(self.input_frame)

#         # --- Control Buttons ---
#         buttons_layout = QVBoxLayout()
#         self.execute_button = FuturisticButton("Execute Command")
#         self.clear_button = FuturisticButton("Clear")
#         buttons_layout.addWidget(self.execute_button)
#         buttons_layout.addWidget(self.clear_button)
#         container_layout.addLayout(buttons_layout)

#         # --- Add container to main layout ---
#         self.layout.addWidget(self.container)

#         # --- Set main window style ---
#         self.setStyleSheet("""
#             QMainWindow {
#                 background-color: rgba(30, 30, 30, 200);
#             }
#         """)

#     def paintEvent(self, event):
#         painter = QPainter(self)
#         painter.setRenderHint(QPainter.RenderHint.Antialiasing)

#         # Create gradient background
#         gradient = QLinearGradient(0, 0, 0, self.height())
#         gradient.setColorAt(0, QColor(26, 26, 26, 250))
#         gradient.setColorAt(1, QColor(13, 13, 13, 250))
#         painter.fillRect(self.rect(), gradient)

#     # Allow moving the frameless window
#     def mousePressEvent(self, event):
#         if event.button() == Qt.MouseButton.LeftButton:
#             self.old_pos = event.globalPosition().toPoint()

#     def mouseMoveEvent(self, event):
#         if event.buttons() == Qt.MouseButton.LeftButton and self.old_pos:
#             delta = event.globalPosition().toPoint() - self.old_pos
#             self.move(self.x() + delta.x(), self.y() + delta.y())
#             self.old_pos = event.globalPosition().toPoint()

#     def mouseReleaseEvent(self, event):
#         self.old_pos = None

# if __name__ == '__main__':
#     app = QApplication(sys.argv)
#     gui = JarvisGUI()
#     gui.show()
#     sys.exit(app.exec())

import pygame
import sys
import math
import time

pygame.init()
WIDTH, HEIGHT = 960, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Friday AI GUI")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Segoe UI", 28, bold=True)

def draw_glow(center, base_radius, color, layers=6, fade_step=30):
    for i in range(layers, 0, -1):
        alpha = 255 - i * fade_step
        radius = base_radius + i * 5
        glow_surf = pygame.Surface((radius*2, radius*2), pygame.SRCALPHA)
        pygame.draw.circle(glow_surf, (*color, alpha), (radius, radius), radius)
        screen.blit(glow_surf, (center[0] - radius, center[1] - radius))

def draw_grid(color, spacing=80):
    for x in range(0, WIDTH, spacing):
        pygame.draw.line(screen, color, (x, 0), (x, HEIGHT), 1)
    for y in range(0, HEIGHT, spacing):
        pygame.draw.line(screen, color, (0, y), (WIDTH, y), 1)

start_time = time.time()
angle = 0

while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    t = time.time() - start_time
    screen.fill((10, 15, 30))

    # HUD Grid
    draw_grid((25, 180, 255), spacing=100)

    # Central glowing sphere
    center = (WIDTH // 2, HEIGHT // 2 - 30)
    pulse = 60 + int(math.sin(t * 2) * 5)
    draw_glow(center, pulse, (0, 255, 255))
    pygame.draw.circle(screen, (0, 255, 255), center, pulse - 5)

    # Rotating aura
    angle += 2
    aura_radius = pulse + 25
    for i in range(0, 360, 20):
        rad = math.radians(i + angle)
        x = center[0] + int(aura_radius * math.cos(rad))
        y = center[1] + int(aura_radius * math.sin(rad))
        pygame.draw.circle(screen, (0, 180, 255), (x, y), 4)

    # Translucent UI overlay panel
    panel = pygame.Surface((WIDTH - 120, HEIGHT - 200), pygame.SRCALPHA)
    pygame.draw.rect(panel, (255, 255, 255, 18), panel.get_rect(), border_radius=20)
    screen.blit(panel, (60, 100))

    # Processing text
    dots = '.' * int((t * 2) % 4)
    text = font.render("Processing" + dots, True, (100, 255, 100))
    screen.blit(text, (WIDTH // 2 - text.get_width() // 2, HEIGHT // 2 + 100))

    pygame.display.flip()
    clock.tick(60)
