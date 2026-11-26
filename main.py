"""Visual-only main window for the heat transfer exercise."""

import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QSlider,
    QVBoxLayout,
    QWidget,
)


class HeatTransfer(QWidget):
    """Main window containing the heat transfer exercise controls."""

    def __init__(self):
        super().__init__()
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Heat Transfer Lab")
        self.resize(1120, 700)
        self.setMinimumSize(900, 600)
        self.setObjectName("heatTransferWindow")

        self.setStyleSheet(
            """
            QWidget#heatTransferWindow {
                background-color: #f3f6fb;
                color: #17243b;
                font-family: "Segoe UI", "Arial", sans-serif;
            }
            QLabel {
                background: transparent;
            }
            QLabel#eyebrow {
                color: #74839b;
                font-size: 11px;
                font-weight: 700;
                letter-spacing: 2px;
            }
            QLabel#pageTitle {
                color: #17243b;
                font-size: 29px;
                font-weight: 700;
            }
            QLabel#subtitle {
                color: #78869c;
                font-size: 13px;
            }
            QLabel#readyBadge {
                color: #368a70;
                background-color: #e3f4ed;
                border-radius: 12px;
                padding: 8px 13px;
                font-size: 11px;
                font-weight: 700;
            }
            QFrame#bodyCard, QFrame#controlCard {
                background-color: #ffffff;
                border: 1px solid #e5eaf2;
                border-radius: 18px;
            }
            QLabel#cardKicker {
                color: #8996a9;
                font-size: 10px;
                font-weight: 700;
                letter-spacing: 1.6px;
            }
            QLabel#bodyTitle {
                color: #17243b;
                font-size: 20px;
                font-weight: 700;
            }
            QLabel#temperatureValue {
                font-size: 40px;
                font-weight: 700;
            }
            QLabel#temperatureUnit {
                color: #7d8ba0;
                font-size: 15px;
                font-weight: 600;
                padding-bottom: 5px;
            }
            QLabel#fieldLabel {
                color: #7b899e;
                font-size: 12px;
                font-weight: 600;
            }
            QLineEdit[readOnly="true"] {
                background-color: #f7f9fc;
                border: 1px solid #e7ecf3;
                border-radius: 9px;
                color: #40516a;
                padding: 10px 12px;
                font-size: 13px;
                selection-background-color: #dce5f2;
            }
            QSlider::groove:horizontal {
                height: 6px;
                background: #e9edf4;
                border-radius: 3px;
            }
            QSlider::sub-page:horizontal {
                border-radius: 3px;
            }
            QSlider::handle:horizontal {
                width: 18px;
                height: 18px;
                margin: -7px 0;
                border: 3px solid #ffffff;
                border-radius: 10px;
            }
            QSlider#hotSlider::sub-page:horizontal {
                background: #ef805d;
            }
            QSlider#hotSlider::handle:horizontal {
                background: #ef805d;
            }
            QSlider#coldSlider::sub-page:horizontal {
                background: #4b9ed4;
            }
            QSlider#coldSlider::handle:horizontal {
                background: #4b9ed4;
            }
            QPushButton {
                min-height: 42px;
                border: 1px solid #e3e9f1;
                border-radius: 10px;
                background-color: #ffffff;
                color: #43536b;
                font-size: 13px;
                font-weight: 600;
            }
            QPushButton:hover {
                background-color: #f5f8fc;
                border-color: #cbd6e5;
            }
            QPushButton#startButton {
                min-height: 52px;
                border: none;
                background-color: #263d5b;
                color: #ffffff;
                font-size: 15px;
                font-weight: 700;
            }
            QPushButton#startButton:hover {
                background-color: #324e70;
            }
            QPushButton#startButton:checked {
                background-color: #d96f4e;
                color: #ffffff;
            }
            """
        )

        page_layout = QVBoxLayout(self)
        page_layout.setContentsMargins(42, 34, 42, 38)
        page_layout.setSpacing(28)

        header_layout = QHBoxLayout()
        header_layout.setSpacing(18)

        heading_layout = QVBoxLayout()
        heading_layout.setSpacing(5)

        eyebrow = QLabel("THERMAL SYSTEMS")
        eyebrow.setObjectName("eyebrow")
        heading_layout.addWidget(eyebrow)

        title = QLabel("Heat Transfer Lab")
        title.setObjectName("pageTitle")
        heading_layout.addWidget(title)

        subtitle = QLabel("Configure two bodies and explore thermal exchange.")
        subtitle.setObjectName("subtitle")
        heading_layout.addWidget(subtitle)
        header_layout.addLayout(heading_layout)
        header_layout.addStretch()

        ready_badge = QLabel("●  READY")
        ready_badge.setObjectName("readyBadge")
        ready_badge.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header_layout.addWidget(ready_badge, alignment=Qt.AlignmentFlag.AlignTop)
        page_layout.addLayout(header_layout)

        cards_layout = QGridLayout()
        cards_layout.setContentsMargins(0, 0, 0, 0)
        cards_layout.setHorizontalSpacing(18)
        cards_layout.setVerticalSpacing(18)
        cards_layout.setColumnStretch(0, 1)
        cards_layout.setColumnStretch(1, 0)
        cards_layout.setColumnStretch(2, 1)

        hot_card, hot_slider, hot_temperature = self._create_body_card(
            body_number="BODY 01",
            body_title="Hot body",
            accent="#ef805d",
            slider_name="hotSlider",
            initial_temperature=75,
        )
        cold_card, cold_slider, cold_temperature = self._create_body_card(
            body_number="BODY 02",
            body_title="Cold body",
            accent="#4b9ed4",
            slider_name="coldSlider",
            initial_temperature=25,
        )
        hot_slider.valueChanged.connect(
            lambda value: hot_temperature.setText(str(value))
        )
        cold_slider.valueChanged.connect(
            lambda value: cold_temperature.setText(str(value))
        )

        controls_card = self._create_controls_card()

        cards_layout.addWidget(hot_card, 0, 0)
        cards_layout.addWidget(controls_card, 0, 1)
        cards_layout.addWidget(cold_card, 0, 2)
        page_layout.addLayout(cards_layout, stretch=1)

        footer = QLabel("All parameter values are read-only in this visual prototype.")
        footer.setObjectName("subtitle")
        footer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        page_layout.addWidget(footer)

    def _create_body_card(
        self, body_number, body_title, accent, slider_name, initial_temperature
    ):
        card = QFrame()
        card.setObjectName("bodyCard")
        card.setMinimumWidth(250)
        layout = QVBoxLayout(card)
        layout.setContentsMargins(24, 25, 24, 24)
        layout.setSpacing(18)

        kicker = QLabel(body_number)
        kicker.setObjectName("cardKicker")
        layout.addWidget(kicker)

        name_row = QHBoxLayout()
        name_row.setSpacing(10)
        accent_mark = QLabel("●")
        accent_mark.setStyleSheet(f"color: {accent}; font-size: 16px;")
        name_row.addWidget(accent_mark)
        name = QLabel(body_title)
        name.setObjectName("bodyTitle")
        name_row.addWidget(name)
        name_row.addStretch()
        layout.addLayout(name_row)

        temperature_row = QHBoxLayout()
        temperature_row.setSpacing(5)
        temperature = QLabel(str(initial_temperature))
        temperature.setObjectName("temperatureValue")
        temperature.setStyleSheet(f"color: {accent};")
        temperature.setMinimumWidth(105)
        temperature.setAlignment(
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter
        )
        temperature_row.addWidget(temperature)
        unit = QLabel("°C")
        unit.setObjectName("temperatureUnit")
        temperature_row.addWidget(unit, alignment=Qt.AlignmentFlag.AlignBottom)
        temperature_row.addStretch()
        layout.addLayout(temperature_row)

        slider = QSlider(Qt.Orientation.Horizontal)
        slider.setObjectName(slider_name)
        slider.setRange(0, 100)
        slider.setValue(initial_temperature)
        slider.setTickPosition(QSlider.TickPosition.NoTicks)
        slider.setAccessibleName(f"{body_title} temperature")
        layout.addWidget(slider)

        range_row = QHBoxLayout()
        low_label = QLabel("0 °C")
        high_label = QLabel("100 °C")
        low_label.setObjectName("subtitle")
        high_label.setObjectName("subtitle")
        range_row.addWidget(low_label)
        range_row.addStretch()
        range_row.addWidget(high_label)
        layout.addLayout(range_row)

        separator = QFrame()
        separator.setFrameShape(QFrame.Shape.HLine)
        separator.setStyleSheet("color: #edf0f5;")
        layout.addWidget(separator)

        layout.addWidget(self._field_label("BODY PROPERTIES"))
        layout.addWidget(self._read_only_field("Mass", "—"))
        layout.addWidget(self._read_only_field("H. Cap.", "—"))
        layout.addStretch()

        return card, slider, temperature

    def _create_controls_card(self):
        card = QFrame()
        card.setObjectName("controlCard")
        card.setFixedWidth(218)
        layout = QVBoxLayout(card)
        layout.setContentsMargins(18, 25, 18, 22)
        layout.setSpacing(14)

        kicker = QLabel("SIMULATION")
        kicker.setObjectName("cardKicker")
        kicker.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(kicker)

        layout.addWidget(self._field_label("CONDUCTIVITY"))
        layout.addWidget(self._read_only_field("Conductivity", "—"))
        layout.addStretch()

        start_button = QPushButton("Start")
        start_button.setObjectName("startButton")
        start_button.setCheckable(True)
        start_button.setCursor(Qt.CursorShape.PointingHandCursor)
        start_button.setAccessibleName("Start simulation")
        layout.addWidget(start_button)

        graphs_button = QPushButton("Graphs")
        graphs_button.setCursor(Qt.CursorShape.PointingHandCursor)
        layout.addWidget(graphs_button)

        about_button = QPushButton("About")
        about_button.setCursor(Qt.CursorShape.PointingHandCursor)
        layout.addWidget(about_button)
        layout.addStretch()

        return card

    @staticmethod
    def _field_label(text):
        label = QLabel(text)
        label.setObjectName("fieldLabel")
        return label

    def _read_only_field(self, label_text, value):
        field_layout = QVBoxLayout()
        field_layout.setSpacing(6)
        field_layout.addWidget(self._field_label(label_text))

        field = QLineEdit(value)
        field.setReadOnly(True)
        field.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        field.setAccessibleName(label_text)
        field_layout.addWidget(field)

        wrapper = QWidget()
        wrapper.setLayout(field_layout)
        return wrapper


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HeatTransfer()
    window.show()
    sys.exit(app.exec())