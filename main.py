import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QDialog,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QPushButton,
    QSlider,
    QVBoxLayout,
    QWidget,
)

from about import AboutWindow


class HeatTransferWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Heat Transfer")
        self.resize(1100, 700)
        self.setMinimumSize(980, 640)
        self.temperatures = [200, 0]
        self.temperature_colors = ["#38bdf8", "#38bdf8"]
        self.graph_window = None
        self.graph_bars = []
        self.graph_values = []
        self.about_window = None

        page_widget = QWidget()
        page_widget.setObjectName("mainPage")
        self.setCentralWidget(page_widget)
        page = QVBoxLayout(page_widget)
        page.setContentsMargins(32, 26, 32, 30)
        page.setSpacing(24)

        header = QHBoxLayout()
        heading = QVBoxLayout()
        title = QLabel("Heat Transfer")
        title.setObjectName("windowTitle")
        subtitle = QLabel("Adjust each body's temperature using its slider")
        subtitle.setObjectName("subtitle")
        heading.addWidget(title)
        heading.addWidget(subtitle)
        header.addLayout(heading)
        header.addStretch()
        page.addLayout(header)

        simulation = QHBoxLayout()
        simulation.setSpacing(0)

        left_body, self.left_slider, self.left_temperature, self.left_block = (
            self._create_body("Body 1 — Left", 0, 200)
        )
        right_body, self.right_slider, self.right_temperature, self.right_block = (
            self._create_body("Body 2 — Right", 1, 0)
        )
        self.left_slider.valueChanged.connect(
            lambda value: self._update_temperature(
                0, value, self.left_temperature, self.left_block
            )
        )
        self.right_slider.valueChanged.connect(
            lambda value: self._update_temperature(
                1, value, self.right_temperature, self.right_block
            )
        )
        self._update_temperature(
            0, self.left_slider.value(), self.left_temperature, self.left_block
        )
        self._update_temperature(
            1, self.right_slider.value(), self.right_temperature, self.right_block
        )

        simulation.addWidget(left_body, 1)
        left_link = QWidget()
        left_link.setObjectName("bridgeLink")
        left_link.setFixedWidth(28)
        left_link.setFixedHeight(24)
        simulation.addWidget(left_link)
        simulation.addWidget(self._create_center_controls())
        right_link = QWidget()
        right_link.setObjectName("bridgeLink")
        right_link.setFixedWidth(28)
        right_link.setFixedHeight(24)
        simulation.addWidget(right_link)
        simulation.addWidget(right_body, 1)
        page.addLayout(simulation, 1)

        self.setStyleSheet(
            """
            QWidget#mainPage { background: #0b1220; color: #e2e8f0; }
            QLabel { color: #cbd5e1; }
            QLabel#windowTitle { color: #f8fafc; font-size: 28px; font-weight: 700; }
            QLabel#subtitle { color: #94a3b8; font-size: 14px; }
            QWidget#bodyPanel {
                background: #111b2d;
                border: 1px solid #26354a;
                border-radius: 18px;
            }
            QLabel#bodyTitle { color: #f1f5f9; font-size: 19px; font-weight: 700; }
            QLabel#bodyBlock {
                border: 1px solid rgba(255, 255, 255, 70);
                border-radius: 12px;
                color: white;
                font-size: 15px;
                font-weight: 700;
            }
            QLabel#temperatureValue {
                background: #172b45;
                color: #e0f2fe;
                border: 1px solid #2d4868;
                border-radius: 9px;
                padding: 9px;
                min-height: 28px;
                font-size: 19px;
                font-weight: 700;
            }
            QLineEdit {
                background: #0d1728;
                color: #e2e8f0;
                border: 1px solid #35445a;
                border-radius: 7px;
                padding: 8px;
                min-height: 22px;
                font-size: 13px;
            }
            QLineEdit:read-only { background: #0d1728; }
            QWidget#centerPanel {
                background: #152238;
                border: 1px solid #2c405b;
                border-radius: 16px;
            }
            QWidget#conductor, QWidget#bridgeLink {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #475569, stop:1 #94a3b8);
                border: 1px solid #64748b;
                border-radius: 7px;
            }
            QLabel#bridgeDescription { color: #a9bdd5; font-size: 12px; }
            QSlider::groove:vertical {
                width: 7px;
                background: #263449;
                border-radius: 3px;
            }
            QSlider::handle:vertical {
                height: 20px;
                margin: 0 -7px;
                border: 2px solid #dbeafe;
                border-radius: 10px;
                background: #60a5fa;
            }
            QPushButton {
                min-height: 42px;
                padding: 0 16px;
                border: 1px solid #35445a;
                border-radius: 9px;
                background: #1b2940;
                color: #e2e8f0;
                font-weight: 600;
            }
            QPushButton:hover { background: #263854; }
            QPushButton#startButton {
                min-height: 54px;
                background: #22c55e;
                border: 1px solid #4ade80;
                color: #052e16;
                font-size: 17px;
                font-weight: 700;
            }
            QPushButton#startButton:hover { background: #4ade80; }
            QPushButton#startButton:checked {
                background: #f97316;
                border-color: #fdba74;
                color: white;
            }
            QPushButton#startButton:checked:hover { background: #ea580c; }
            QPushButton#secondaryButton {
                background: #1a2b43;
                color: #bfdbfe;
                border-color: #344b68;
            }
            QPushButton#secondaryButton:hover { background: #263d5b; }
            QDialog#graphWindow {
                background: #0b1220;
                color: #e2e8f0;
            }
            """
        )

    def _create_body(self, title, index, initial_temperature):
        panel = QWidget()
        panel.setObjectName("bodyPanel")
        panel.setMinimumWidth(310)
        layout = QVBoxLayout(panel)
        if index == 0:
            layout.setContentsMargins(20, 20, 0, 20)
        else:
            layout.setContentsMargins(0, 20, 20, 20)
        layout.setSpacing(16)

        body_title = QLabel(title)
        body_title.setObjectName("bodyTitle")
        body_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(body_title)

        temperature_area = QHBoxLayout()
        temperature_area.setSpacing(18)
        slider = QSlider(Qt.Orientation.Vertical)
        slider.setRange(0, 250)
        slider.setValue(initial_temperature)
        slider.setTickPosition(QSlider.TickPosition.TicksBothSides)
        slider.setTickInterval(50)
        slider.setMinimumHeight(190)

        body_block = QLabel(f"BODY {index + 1}")
        body_block.setObjectName("bodyBlock")
        body_block.setAlignment(Qt.AlignmentFlag.AlignCenter)
        body_block.setFixedSize(104, 142)

        if index == 0:
            temperature_area.addWidget(slider)
            temperature_area.addStretch()
            temperature_area.addWidget(body_block)
        else:
            temperature_area.addWidget(body_block)
            temperature_area.addStretch()
            temperature_area.addWidget(slider)
        layout.addLayout(temperature_area, 1)

        temperature_value = QLabel(f"{initial_temperature:.1f} °C")
        temperature_value.setObjectName("temperatureValue")
        temperature_value.setAlignment(Qt.AlignmentFlag.AlignCenter)

        fields = QFormLayout()
        fields.setHorizontalSpacing(12)
        fields.setVerticalSpacing(10)
        fields.addRow("Temperature", temperature_value)
        fields.addRow("Mass", self._read_only_field("10.00 kg"))
        fields.addRow("H. Cap.", self._read_only_field("0.40 J/(kg·°C)"))
        if index == 0:
            fields.setContentsMargins(0, 0, 20, 0)
        else:
            fields.setContentsMargins(20, 0, 0, 0)
        layout.addLayout(fields)

        return panel, slider, temperature_value, body_block

    @staticmethod
    def _read_only_field(value):
        field = QLineEdit(value)
        field.setAlignment(Qt.AlignmentFlag.AlignCenter)
        field.setReadOnly(True)
        return field

    def _create_center_controls(self):
        center = QWidget()
        center.setObjectName("centerPanel")
        center.setMinimumWidth(230)
        center.setMaximumWidth(250)
        layout = QVBoxLayout(center)
        layout.setContentsMargins(0, 20, 0, 20)
        layout.setSpacing(14)

        title = QLabel("Thermal bridge")
        title.setObjectName("bodyTitle")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        conductivity = QFormLayout()
        conductivity.setVerticalSpacing(8)
        self.conductivity_field = self._read_only_field("1.00 W/(m·°C)")
        conductivity.addRow("Conductivity", self.conductivity_field)
        layout.addLayout(conductivity)

        description = QLabel("Heat flows between the bodies")
        description.setObjectName("bridgeDescription")
        description.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(description)

        layout.addStretch(1)
        connector = QWidget()
        connector.setObjectName("conductor")
        connector.setFixedHeight(24)
        layout.addWidget(connector)
        layout.addStretch(3)

        self.start_button = QPushButton("Start")
        self.start_button.setObjectName("startButton")
        self.start_button.setCheckable(True)
        self.start_button.toggled.connect(self._update_start_button)
        layout.addWidget(self.start_button)

        buttons = QHBoxLayout()
        graphs_button = QPushButton("Graphs")
        graphs_button.setObjectName("secondaryButton")
        graphs_button.clicked.connect(self.show_graphs)
        about_button = QPushButton("About")
        about_button.setObjectName("secondaryButton")
        about_button.clicked.connect(self.show_about)
        buttons.addWidget(graphs_button)
        buttons.addWidget(about_button)
        layout.addLayout(buttons)
        return center

    def _update_temperature(self, index, value, label, body_block):
        self.temperatures[index] = value
        label.setText(f"{value:.1f} °C")
        ratio = max(0, min(1, value / 250))
        red = round(56 + (249 - 56) * ratio)
        green = round(189 + (115 - 189) * ratio)
        blue = round(248 + (22 - 248) * ratio)
        color = f"#{red:02x}{green:02x}{blue:02x}"
        self.temperature_colors[index] = color
        body_block.setStyleSheet(
            "QLabel#bodyBlock {"
            f"background: qlineargradient(x1:0, y1:0, x2:0, y2:1,"
            f" stop:0 {color}, stop:1 #1e293b);"
            "}"
        )
        if self.graph_window is not None:
            self.graph_values[index].setText(f"{value:.1f} °C")
            self.graph_bars[index].setFixedWidth(max(2, round(value / 250 * 240)))
            self.graph_bars[index].setStyleSheet(
                "QLabel {"
                f"background: qlineargradient(x1:0, y1:0, x2:1, y2:0,"
                f" stop:0 {color}, stop:1 #1e293b);"
                "border-radius: 6px;"
                "}"
            )

    def _update_start_button(self, started):
        self.start_button.setText("Stop" if started else "Start")

    def show_graphs(self):
        self.graph_window = QDialog(self)
        self.graph_window.setObjectName("graphWindow")
        self.graph_window.setWindowTitle("Temperature graphs")
        self.graph_window.resize(620, 280)
        layout = QVBoxLayout(self.graph_window)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(18)

        title = QLabel("Current body temperatures")
        title.setObjectName("bodyTitle")
        layout.addWidget(title)

        self.graph_bars = []
        self.graph_values = []
        for index, name in enumerate(("Body 1 — Left", "Body 2 — Right")):
            row = QHBoxLayout()
            name_label = QLabel(name)
            name_label.setMinimumWidth(120)

            track = QWidget()
            track.setFixedSize(240, 26)
            track.setStyleSheet(
                "background: #1e293b; border: 1px solid #334155; border-radius: 6px;"
            )
            track_layout = QHBoxLayout(track)
            track_layout.setContentsMargins(0, 0, 0, 0)
            track_layout.setSpacing(0)
            bar = QLabel()
            bar.setFixedHeight(26)
            bar.setStyleSheet(
                "QLabel {"
                f"background: qlineargradient(x1:0, y1:0, x2:1, y2:0,"
                f" stop:0 {self.temperature_colors[index]}, stop:1 #1e293b);"
                "border-radius: 6px;"
                "}"
            )
            bar.setFixedWidth(max(2, round(self.temperatures[index] / 250 * 240)))
            track_layout.addWidget(bar)
            track_layout.addStretch()

            value_label = QLabel(f"{self.temperatures[index]:.1f} °C")
            value_label.setMinimumWidth(72)
            row.addWidget(name_label)
            row.addWidget(track)
            row.addWidget(value_label)
            layout.addLayout(row)
            self.graph_bars.append(bar)
            self.graph_values.append(value_label)
        layout.addStretch()

        self.graph_window.show()

    def show_about(self):
        if self.about_window is None:
            self.about_window = AboutWindow()
        self.about_window.show()
        self.about_window.raise_()
        self.about_window.activateWindow()


def main():
    app = QApplication(sys.argv)
    window = HeatTransferWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
