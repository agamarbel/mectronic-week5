"""Visual-only main window for the heat transfer exercise."""

import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QDoubleSpinBox,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSlider,
    QVBoxLayout,
    QWidget,
)


class HeatTransfer(QWidget):
    """Main window containing the heat transfer exercise controls."""

    def __init__(self):
        super().__init__()
        self.about_window = None
        self.graph_window = None
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Heat Transfer Lab")
        self.resize(1120, 840)
        self.setMinimumSize(900, 760)
        self.setObjectName("heatTransferWindow")

        self.setStyleSheet(
            """
            QWidget#heatTransferWindow {
                background-color: #f3f6fb;
                color: #17243b;
                font-family: "Segoe UI", "Arial", sans-serif;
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
            QWidget#bodyCard, QWidget#controlCard {
                background-color: #ffffff;
                border: 1px solid #e5eaf2;
                border-radius: 18px;
            }
            QWidget#heatFlowTrack {
                background-color: #fff0eb;
                border: 1px solid #ffd9ce;
                border-radius: 22px;
            }
            QLabel#heatArrow {
                color: #e85e4f;
                font-size: 21px;
                font-weight: 700;
            }
            QWidget#tankContainer {
                background-color: #f8fafc;
                border: 2px solid #dfe7f0;
                border-radius: 13px;
            }
            QWidget#liquidFill {
                border: none;
                border-radius: 6px;
            }
            QLabel#cardKicker {
                color: #8996a9;
                font-size: 10px;
                font-weight: 700;
                letter-spacing: 1.6px;
            }
            QLabel#flowDirection {
                color: #8592a5;
                font-size: 10px;
                font-weight: 700;
                letter-spacing: 1px;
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
            QLabel#inputLabel {
                color: #7b899e;
                font-size: 12px;
                font-weight: 600;
            }
            QDoubleSpinBox {
                min-height: 36px;
                background-color: #f7f9fc;
                border: 1px solid #e7ecf3;
                border-radius: 9px;
                color: #40516a;
                padding: 4px 10px;
                font-size: 13px;
            }
            QDoubleSpinBox::up-button, QDoubleSpinBox::down-button {
                width: 28px;
                height: 16px;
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
            QSlider#hotSlider::sub-page:horizontal, QSlider#hotSlider::handle:horizontal {
                background: #ef805d;
            }
            QSlider#coldSlider::sub-page:horizontal, QSlider#coldSlider::handle:horizontal {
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
        page_layout.setContentsMargins(38, 30, 38, 30)
        page_layout.setSpacing(22)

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

        subtitle = QLabel("Set the body temperatures and review system properties.")
        subtitle.setObjectName("subtitle")
        heading_layout.addWidget(subtitle)
        header_layout.addLayout(heading_layout)
        header_layout.addStretch()

        ready_badge = QLabel("●  READY")
        ready_badge.setObjectName("readyBadge")
        ready_badge.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header_layout.addWidget(ready_badge, alignment=Qt.AlignmentFlag.AlignTop)
        page_layout.addLayout(header_layout)

        (
            hot_card,
            hot_slider,
            hot_temperature,
            hot_liquid,
            hot_mass_input,
            hot_hcap_input,
        ) = self._create_body_card(
            body_number="BODY 01",
            body_title="Hot body",
            accent="#ef805d",
            slider_name="hotSlider",
            initial_temperature=75,
        )
        (
            cold_card,
            cold_slider,
            cold_temperature,
            cold_liquid,
            cold_mass_input,
            cold_hcap_input,
        ) = self._create_body_card(
            body_number="BODY 02",
            body_title="Cold body",
            accent="#4b9ed4",
            slider_name="coldSlider",
            initial_temperature=25,
        )
        self.hot_slider = hot_slider
        self.cold_slider = cold_slider
        self.hot_temperature = hot_temperature
        self.cold_temperature = cold_temperature
        self.hot_liquid = hot_liquid
        self.cold_liquid = cold_liquid
        self.hot_mass_input = hot_mass_input
        self.hot_hcap_input = hot_hcap_input
        self.cold_mass_input = cold_mass_input
        self.cold_hcap_input = cold_hcap_input
        hot_slider.valueChanged.connect(self._update_hot_temperature)
        cold_slider.valueChanged.connect(self._update_cold_temperature)

        body_row = QHBoxLayout()
        body_row.setSpacing(18)
        body_row.addWidget(hot_card, 1)
        body_row.addWidget(self._create_heat_flow())
        body_row.addWidget(cold_card, 1)
        page_layout.addLayout(body_row, stretch=1)

        page_layout.addWidget(self._create_controls_card())

        footer = QLabel("Visual prototype • no heat-transfer calculation")
        footer.setObjectName("subtitle")
        footer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        page_layout.addWidget(footer)

    def _create_body_card(
        self, body_number, body_title, accent, slider_name, initial_temperature
    ):
        card = QWidget()
        card.setObjectName("bodyCard")
        card.setMinimumWidth(250)
        layout = QVBoxLayout(card)
        layout.setContentsMargins(24, 12, 24, 12)
        layout.setSpacing(6)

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
        layout.addStretch(1)

        tank = QWidget()
        tank.setObjectName("tankContainer")
        tank.setFixedSize(150, 72)
        tank_layout = QVBoxLayout(tank)
        tank_layout.setContentsMargins(5, 5, 5, 5)
        tank_layout.setSpacing(0)
        tank_layout.addStretch()

        liquid = QWidget()
        liquid.setObjectName("liquidFill")
        liquid.setFixedHeight(52)
        liquid.setStyleSheet(
            "background-color: "
            + self._temperature_color(initial_temperature)
            + "; border-radius: 6px;"
        )
        tank_layout.addWidget(liquid)
        layout.addWidget(tank, alignment=Qt.AlignmentFlag.AlignHCenter)

        temperature_row = QHBoxLayout()
        temperature_row.setSpacing(5)
        temperature = QLabel(str(initial_temperature))
        temperature.setObjectName("temperatureValue")
        temperature.setStyleSheet(
            "color: " + self._temperature_color(initial_temperature) + ";"
        )
        temperature.setMinimumWidth(105)
        temperature.setAlignment(Qt.AlignmentFlag.AlignLeft)
        temperature_row.addWidget(temperature)
        unit = QLabel("°C")
        unit.setObjectName("temperatureUnit")
        temperature_row.addWidget(unit, alignment=Qt.AlignmentFlag.AlignBottom)
        temperature_row.addStretch()
        layout.addLayout(temperature_row)

        slider = QSlider(Qt.Orientation.Horizontal)
        slider.setObjectName(slider_name)
        slider.setRange(0, 200)
        slider.setValue(initial_temperature)
        slider.setTickPosition(QSlider.TickPosition.NoTicks)
        layout.addWidget(slider)

        range_row = QHBoxLayout()
        low_label = QLabel("0 °C")
        high_label = QLabel("200 °C")
        low_label.setObjectName("subtitle")
        high_label.setObjectName("subtitle")
        range_row.addWidget(low_label)
        range_row.addStretch()
        range_row.addWidget(high_label)
        layout.addLayout(range_row)
        layout.addStretch(1)

        separator = QWidget()
        separator.setFixedHeight(1)
        separator.setStyleSheet("background-color: #edf0f5;")
        layout.addWidget(separator)

        layout.addWidget(self._input_label("BODY PROPERTIES"))
        layout.addStretch(1)
        mass_row, mass_input = self._double_spin_input(
            "Mass", 0.01, 1000.00, 10.00, " kg"
        )
        hcap_row, hcap_input = self._double_spin_input(
            "H. Cap.", 0.01, 10000.00, 0.40, " J/kg°C"
        )
        layout.addWidget(mass_row)
        layout.addWidget(hcap_row)
        layout.addStretch()

        return card, slider, temperature, liquid, mass_input, hcap_input

    def _create_heat_flow(self):
        flow_panel = QWidget()
        flow_panel.setFixedWidth(150)
        layout = QVBoxLayout(flow_panel)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(12)
        layout.addStretch()

        label = QLabel("HEAT FLOW")
        label.setObjectName("cardKicker")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(label)

        track = QWidget()
        track.setObjectName("heatFlowTrack")
        track.setFixedSize(150, 46)
        track_layout = QHBoxLayout(track)
        track_layout.setContentsMargins(9, 0, 9, 0)
        track_layout.setSpacing(5)
        layout.addWidget(track, alignment=Qt.AlignmentFlag.AlignCenter)

        for _ in range(3):
            arrow = QLabel("→")
            arrow.setObjectName("heatArrow")
            arrow.setAlignment(Qt.AlignmentFlag.AlignCenter)
            track_layout.addWidget(arrow, 1)

        direction = QLabel("HOT  >  COLD")
        direction.setObjectName("flowDirection")
        direction.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(direction)
        layout.addStretch()
        return flow_panel

    def _create_controls_card(self):
        card = QWidget()
        card.setObjectName("controlCard")
        layout = QHBoxLayout(card)
        layout.setContentsMargins(22, 18, 22, 18)
        layout.setSpacing(16)

        kicker = QLabel("SIMULATION")
        kicker.setObjectName("cardKicker")
        kicker.setAlignment(Qt.AlignmentFlag.AlignLeft)
        layout.addWidget(kicker)

        conductivity_row, self.conductivity_input = self._double_spin_input(
            "Conductivity", 0.01, 1000.00, 1.00, " J/s°C"
        )
        conductivity_row.setFixedWidth(220)
        layout.addWidget(conductivity_row)
        layout.addStretch(1)

        separator = QWidget()
        separator.setFixedSize(1, 52)
        separator.setStyleSheet("background-color: #e8edf4;")
        layout.addWidget(separator)

        start_button = QPushButton("Start")
        start_button.setObjectName("startButton")
        start_button.setCheckable(True)
        start_button.setMinimumWidth(150)
        self.start_button = start_button
        layout.addWidget(start_button)

        graphs_button = QPushButton("Graphs")
        graphs_button.setMinimumWidth(120)
        self.graphs_button = graphs_button
        layout.addWidget(graphs_button)

        about_button = QPushButton("About")
        about_button.setMinimumWidth(120)
        self.about_button = about_button
        layout.addWidget(about_button)
        layout.addStretch(1)

        return card

    def _update_hot_temperature(self, value):
        color = self._temperature_color(value)
        self.hot_temperature.setText(str(value))
        self.hot_temperature.setStyleSheet("color: " + color + ";")
        self.hot_liquid.setStyleSheet(
            "background-color: " + color + "; border-radius: 6px;"
        )

    def _update_cold_temperature(self, value):
        color = self._temperature_color(value)
        self.cold_temperature.setText(str(value))
        self.cold_temperature.setStyleSheet("color: " + color + ";")
        self.cold_liquid.setStyleSheet(
            "background-color: " + color + "; border-radius: 6px;"
        )

    def _temperature_color(self, temperature):
        colors = [
            "#2b78b8",
            "#347eb5",
            "#3d84b1",
            "#488aad",
            "#5590a9",
            "#638ea3",
            "#738d9a",
            "#838d91",
            "#938c87",
            "#a08a7f",
            "#ad8675",
            "#b57f68",
            "#bd7656",
            "#c96e43",
            "#d46532",
            "#dd5d2b",
            "#e25329",
            "#e2482b",
            "#df3e2f",
            "#d93632",
            "#d12f35",
        ]
        temperature = max(0, min(temperature, 200))
        color_index = min((temperature + 5) // 10, len(colors) - 1)
        return colors[color_index]

    def _input_label(self, text):
        label = QLabel(text)
        label.setObjectName("inputLabel")
        return label

    def _double_spin_input(self, label_text, minimum, maximum, value, suffix):
        input_layout = QVBoxLayout()
        input_layout.setSpacing(6)
        input_layout.addWidget(self._input_label(label_text))

        spin_box = QDoubleSpinBox()
        spin_box.setRange(minimum, maximum)
        spin_box.setDecimals(2)
        spin_box.setSingleStep(0.01)
        spin_box.setValue(value)
        spin_box.setSuffix(suffix)
        spin_box.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.PlusMinus)
        spin_box.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)

        input_layout.addWidget(spin_box)

        input_widget = QWidget()
        input_widget.setLayout(input_layout)
        return input_widget, spin_box


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HeatTransfer()
    window.show()
    sys.exit(app.exec())