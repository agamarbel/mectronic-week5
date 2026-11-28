"""Visual-only main window for the heat transfer exercise."""

import sys

from about import AboutWindow
from Body import Body
from graph import GraphWindow
from PySide6.QtCore import Qt, QTimer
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
        self.hot_body = None
        self.cold_body = None
        self.conductivity = 0.0
        self.timer = QTimer(self)
        self.timer.timeout.connect(self._timer_method)
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Heat Transfer Lab")
        self.resize(1120, 840)
        self.setMinimumSize(900, 760)
        self.setObjectName("heatTransferWindow")

        self.setStyleSheet(
            """
            QWidget#heatTransferWindow {
                background-color: #eef2f7;
                color: #17243b;
            }
            QLabel#eyebrow, QLabel#cardKicker, QLabel#flowDirection,
            QLabel#hotBodyKicker, QLabel#coldBodyKicker,
            QLabel#pageTitle, QLabel#bodyTitle {
                font-weight: 700;
            }
            QLabel#pageTitle, QLabel#bodyTitle {
                color: #17243b;
            }
            QLabel#eyebrow {
                color: #74839b;
                font-size: 11px;
            }
            QLabel#pageTitle {
                font-size: 29px;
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
                border: 1px solid #dce3ec;
                border-radius: 18px;
            }
            QWidget#heatFlowTrack {
                background-color: #fff4ef;
                border: 1px solid #f1d8cf;
                border-radius: 20px;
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
            QLabel#cardKicker, QLabel#flowDirection {
                font-size: 10px;
            }
            QLabel#cardKicker {
                color: #8996a9;
            }
            QLabel#flowDirection {
                color: #8592a5;
            }
            QLabel#hotBodyKicker, QLabel#coldBodyKicker {
                border-radius: 8px;
                padding: 5px 8px;
                font-size: 10px;
            }
            QLabel#hotBodyKicker {
                color: #a95f43;
                background-color: #fff0e9;
            }
            QLabel#coldBodyKicker {
                color: #3c789b;
                background-color: #edf5fb;
            }
            QLabel#bodyTitle {
                font-size: 20px;
            }
            QLabel#temperatureValue {
                font-size: 40px;
                font-weight: 700;
            }
            QLabel#temperatureUnit, QLabel#inputLabel, QPushButton {
                font-weight: 600;
            }
            QLabel#temperatureUnit {
                color: #7d8ba0;
                font-size: 15px;
                padding: 0 0 5px 0;
            }
            QLabel#inputLabel {
                color: #7b899e;
                font-size: 12px;
            }
            QLabel#temperatureDifference {
                color: #40516a;
                background-color: #f1f5f9;
                border: 1px solid #dce3ec;
                border-radius: 12px;
                padding: 6px 10px;
                font-size: 13px;
                font-weight: 700;
            }
            QDoubleSpinBox, QPushButton {
                font-size: 13px;
            }
            QDoubleSpinBox {
                min-height: 36px;
                background-color: #f7f9fc;
                border: 1px solid #e7ecf3;
                border-radius: 9px;
                color: #40516a;
                padding: 4px 10px;
            }
            QPushButton {
                min-height: 44px;
                border: 1px solid #e3e9f1;
                border-radius: 10px;
                background-color: #ffffff;
                color: #43536b;
            }
            QPushButton:hover {
                background-color: #f5f8fc;
                border: 1px solid #cbd6e5;
            }
            QPushButton#startButton {
                min-height: 46px;
                border: none;
                background-color: #263d5b;
                color: #ffffff;
                font-size: 15px;
                font-weight: 700;
            }
            QPushButton#startButton:hover {
                background-color: #324e70;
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

        self.ready_badge = QLabel("●  READY")
        self.ready_badge.setObjectName("readyBadge")
        self.ready_badge.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header_layout.addWidget(self.ready_badge, alignment=Qt.AlignmentFlag.AlignTop)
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
        self._update_temperature_summary()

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
        if body_number == "BODY 01":
            kicker.setObjectName("hotBodyKicker")
            kicker.setFixedWidth(82)
        else:
            kicker.setObjectName("coldBodyKicker")
            kicker.setFixedWidth(82)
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
        slider.setMinimumHeight(21)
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

        layout.addStretch(1)
        layout.addWidget(self._input_label("BODY PROPERTIES"))
        mass_input_widget, mass_input = self._double_spin_input(
            "Mass", 0.01, 1000.00, 10.00, " kg"
        )
        hcap_input_widget, hcap_input = self._double_spin_input(
            "H. Cap.", 0.01, 10000.00, 0.40, " J/kg°C"
        )
        properties_row = QHBoxLayout()
        properties_row.setSpacing(12)
        properties_row.addWidget(mass_input_widget, 1)
        properties_row.addWidget(hcap_input_widget, 1)
        layout.addLayout(properties_row)
        layout.addStretch()

        return card, slider, temperature, liquid, mass_input, hcap_input

    def _create_heat_flow(self):
        flow_panel = QWidget()
        flow_panel.setFixedWidth(136)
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
        track.setFixedSize(132, 44)
        track_layout = QHBoxLayout(track)
        track_layout.setContentsMargins(6, 0, 6, 0)
        track_layout.setSpacing(3)
        layout.addWidget(track, alignment=Qt.AlignmentFlag.AlignCenter)

        self.heat_flow_arrows = []
        for _ in range(3):
            arrow = QLabel("→")
            arrow.setObjectName("heatArrow")
            arrow.setAlignment(Qt.AlignmentFlag.AlignCenter)
            track_layout.addWidget(arrow, 1)
            self.heat_flow_arrows.append(arrow)

        self.heat_flow_direction = QLabel()
        self.heat_flow_direction.setObjectName("flowDirection")
        self.heat_flow_direction.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.heat_flow_direction)
        layout.addStretch()
        return flow_panel

    def _create_controls_card(self):
        card = QWidget()
        card.setObjectName("controlCard")
        layout = QHBoxLayout(card)
        layout.setContentsMargins(22, 18, 22, 18)
        layout.setSpacing(12)

        simulation_section = QWidget()
        simulation_layout = QVBoxLayout(simulation_section)
        simulation_layout.setContentsMargins(0, 0, 0, 0)
        simulation_layout.setSpacing(6)
        kicker = QLabel("SIMULATION")
        kicker.setObjectName("cardKicker")
        kicker.setAlignment(Qt.AlignmentFlag.AlignLeft)
        simulation_layout.addWidget(kicker)

        values_row = QHBoxLayout()
        values_row.setSpacing(12)
        conductivity_row, self.conductivity_input = self._double_spin_input(
            "Conductivity", 0.01, 1000.00, 1.00, " J/s°C"
        )
        conductivity_row.setFixedWidth(180)
        values_row.addWidget(conductivity_row)
        self.temperature_difference = QLabel()
        self.temperature_difference.setObjectName("temperatureDifference")
        values_row.addWidget(
            self.temperature_difference, alignment=Qt.AlignmentFlag.AlignVCenter
        )
        simulation_layout.addLayout(values_row)
        layout.addWidget(simulation_section)

        separator = QWidget()
        separator.setFixedSize(1, 52)
        separator.setStyleSheet("background-color: #e8edf4;")
        layout.addWidget(separator)

        start_button = QPushButton("Start")
        start_button.setObjectName("startButton")
        start_button.setCheckable(True)
        start_button.setMinimumWidth(150)
        self.start_button = start_button
        self.start_button.clicked.connect(self._toggle_simulation)
        layout.addWidget(start_button)

        graphs_button = QPushButton("Graphs")
        graphs_button.setMinimumWidth(120)
        self.graphs_button = graphs_button
        self.graphs_button.clicked.connect(self._open_graph_window)
        layout.addWidget(graphs_button)

        about_button = QPushButton("About")
        about_button.setMinimumWidth(120)
        self.about_button = about_button
        self.about_button.clicked.connect(self._open_about_window)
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
        self._update_temperature_summary()

    def _update_cold_temperature(self, value):
        color = self._temperature_color(value)
        self.cold_temperature.setText(str(value))
        self.cold_temperature.setStyleSheet("color: " + color + ";")
        self.cold_liquid.setStyleSheet(
            "background-color: " + color + "; border-radius: 6px;"
        )
        self._update_temperature_summary()

    def _update_temperature_summary(self):
        hot_value = self.hot_slider.value()
        cold_value = self.cold_slider.value()

        if hot_value > cold_value:
            arrow_text = "→"
            direction_text = "BODY 01  >  BODY 02"
        elif hot_value < cold_value:
            arrow_text = "←"
            direction_text = "BODY 01  <  BODY 02"
        else:
            arrow_text = "="
            direction_text = "EQUILIBRIUM"

        for arrow in self.heat_flow_arrows:
            arrow.setText(arrow_text)
        self.heat_flow_direction.setText(direction_text)
        self.temperature_difference.setText(
            "ΔT = " + str(abs(hot_value - cold_value)) + " °C"
        )

    def _toggle_simulation(self, is_running):
        if is_running:
            hot_temperature = self.hot_slider.value()
            cold_temperature = self.cold_slider.value()
            hot_mass = self.hot_mass_input.value()
            hot_heat_capacity = self.hot_hcap_input.value()
            cold_mass = self.cold_mass_input.value()
            cold_heat_capacity = self.cold_hcap_input.value()
            conductivity = self.conductivity_input.value()

            self.hot_body = Body(hot_mass, hot_heat_capacity, hot_temperature)
            self.cold_body = Body(cold_mass, cold_heat_capacity, cold_temperature)
            self.conductivity = conductivity

            self.start_button.setText("Stop")
            self.ready_badge.setText("●  RUNNING")
            self.ready_badge.setStyleSheet(
                "color: #9b6517; background-color: #fff0d5;"
            )
            self.timer.start(100)
        else:
            self.timer.stop()
            self.start_button.setText("Start")
            self.ready_badge.setText("●  READY")
            self.ready_badge.setStyleSheet("")

    def _timer_method(self):
        if self.hot_body is None or self.cold_body is None:
            return

        dt = 0.1
        q = (
            self.conductivity
            * (self.hot_body.temperature - self.cold_body.temperature)
            * dt
        )

        hot_temperature = self.hot_body.add_heat(-q)
        cold_temperature = self.cold_body.add_heat(q)

        if hot_temperature < 0:
            hot_temperature = 0
            self.hot_body.temperature = 0
        elif hot_temperature > 200:
            hot_temperature = 200
            self.hot_body.temperature = 200

        if cold_temperature < 0:
            cold_temperature = 0
            self.cold_body.temperature = 0
        elif cold_temperature > 200:
            cold_temperature = 200
            self.cold_body.temperature = 200

        hot_slider_value = round(hot_temperature)
        cold_slider_value = round(cold_temperature)

        self.hot_slider.blockSignals(True)
        self.cold_slider.blockSignals(True)
        self.hot_slider.setValue(hot_slider_value)
        self.cold_slider.setValue(cold_slider_value)
        self.hot_slider.blockSignals(False)
        self.cold_slider.blockSignals(False)

        self._update_hot_temperature(hot_slider_value)
        self._update_cold_temperature(cold_slider_value)

    def _open_about_window(self):
        if self.about_window is None:
            self.about_window = AboutWindow()
        self.about_window.show()
        self.about_window.raise_()
        self.about_window.activateWindow()

    def _open_graph_window(self):
        if self.graph_window is None:
            self.graph_window = GraphWindow(self)
        self.graph_window.show()
        self.graph_window.raise_()
        self.graph_window.activateWindow()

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
        input_layout.setContentsMargins(0, 0, 0, 0)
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