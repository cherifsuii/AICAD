import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QToolBar, QPushButton, QGraphicsView,
    QGraphicsScene, QWidget, QVBoxLayout, QTextEdit, QDockWidget,
    QStatusBar
)
from PyQt6.QtGui import QColor, QPainter, QPen, QBrush
from PyQt6.QtCore import Qt, QRectF

class GridScene(QGraphicsScene):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.grid_size = 10
        self.background_color = QColor(0, 0, 0)
        self.grid_color = QColor(40, 40, 40)

    def drawBackground(self, painter, rect):
        painter.setBrush(QBrush(self.background_color))
        painter.drawRect(rect)

        left = int(rect.left())
        right = int(rect.right())
        top = int(rect.top())
        bottom = int(rect.bottom())

        first_left = left - (left % self.grid_size)
        first_top = top - (top % self.grid_size)

        pen = QPen(self.grid_color)
        painter.setPen(pen)

        for x in range(first_left, right, self.grid_size):
            painter.drawLine(x, top, x, bottom)
        for y in range(first_top, bottom, self.grid_size):
            painter.drawLine(left, y, right, y)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("AI-CAD")
        self.setGeometry(100, 100, 1200, 700)

        # Left Toolbar
        left_toolbar = QToolBar("Tools")
        left_toolbar.setMovable(False)
        self.addToolBar(Qt.ToolBarArea.LeftToolBarArea, left_toolbar)

        line_button = QPushButton("Line")
        circle_button = QPushButton("Circle")
        hole_button = QPushButton("Hole")

        left_toolbar.addWidget(line_button)
        left_toolbar.addWidget(circle_button)
        left_toolbar.addWidget(hole_button)

        # Central Graphics View
        self.scene = GridScene()
        self.view = QGraphicsView(self.scene)
        self.view.setRenderHint(QPainter.RenderHint.Antialiasing)
        self.setCentralWidget(self.view)

        # Right Panel
        right_dock = QDockWidget("Generator", self)
        right_dock.setAllowedAreas(Qt.DockWidgetArea.RightDockWidgetArea)
        self.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, right_dock)

        right_panel_widget = QWidget()
        right_panel_layout = QVBoxLayout(right_panel_widget)

        self.text_edit = QTextEdit()
        generate_button = QPushButton("Generate")

        right_panel_layout.addWidget(self.text_edit)
        right_panel_layout.addWidget(generate_button)

        right_dock.setWidget(right_panel_widget)

        # Status Bar
        self.setStatusBar(QStatusBar(self))
        self.statusBar().showMessage("AI-CAD 0.1 - Ready")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    app.setStyle('Fusion')

    # Set a dark palette
    palette = QPalette()
    palette.setColor(QPalette.ColorRole.Window, QColor(53, 53, 53))
    palette.setColor(QPalette.ColorRole.WindowText, Qt.GlobalColor.white)
    palette.setColor(QPalette.ColorRole.Base, QColor(25, 25, 25))
    palette.setColor(QPalette.ColorRole.AlternateBase, QColor(53, 53, 53))
    palette.setColor(QPalette.ColorRole.ToolTipBase, Qt.GlobalColor.white)
    palette.setColor(QPalette.ColorRole.ToolTipText, Qt.GlobalColor.white)
    palette.setColor(QPalette.ColorRole.Text, Qt.GlobalColor.white)
    palette.setColor(QPalette.ColorRole.Button, QColor(53, 53, 53))
    palette.setColor(QPalette.ColorRole.ButtonText, Qt.GlobalColor.white)
    palette.setColor(QPalette.ColorRole.BrightText, Qt.GlobalColor.red)
    palette.setColor(QPalette.ColorRole.Link, QColor(42, 130, 218))
    palette.setColor(QPalette.ColorRole.Highlight, QColor(42, 130, 218))
    palette.setColor(QPalette.ColorRole.HighlightedText, Qt.GlobalColor.black)
    app.setPalette(palette)

    main_win = MainWindow()
    main_win.show()
    sys.exit(app.exec())