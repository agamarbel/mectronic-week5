from __future__ import annotations

import sys

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QColor, QPainter, QPen
from PySide6.QtWidgets import (
    QApplication,
    QDialog,
    QFrame,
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


class BodyPanel(QWidget):
    temperature_changed = Signal(float)

    def __init__(
        self,
        name: str,
        initial_temperature: int,
        slider_on_right: bool = False,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self.name = name
        self.setMinimumWidth(255)

        slider = QSlider(Qt.Orientation.Vertical)
        slider.setRange(0, 250)
        slider.setValue(initial_temperature)
        slider.setTickPosition(QSlider.TickPosition.TicksBothSides)
        slider.setTickInterval(50)
        slider.setMinimumHeight(230)
        slider.valueChanged.connect(self._show_temperature)

        body_layout = QVBoxLayout()
        body_layout.setSpacing(14)
        body_layout.addSpacing(140)

        self.body_block = QFrame()
        self.body_block.setObjectName("bodyBlock")
        self.body_block.setFixedSize(96, 130)
        body_layout.addWidget(self.body_block, alignment=Qt.AlignmentFlag.AlignHCenter)

        self.temperature_value = QLabel()
        self.temperature_value.setObjectName("temperatureValue")
        self.temperature_value.setAlignment(Qt.AlignmentFlag.AlignCenter)
        temperature_row = self._value_row(
            "Temp.", self.temperature_value, label_on_right=slider_on_right
        )
        body_layout.addLayout(temperature_row)

        self.mass_input = self._data_input("10.00 kg")
        body_layout.addLayout(
            self._value_row("Mass", self.mass_input, label_on_right=slider_on_right)
        )

        self.heat_capacity_input = self._data_input("0.40 J/kg°C")
        body_layout.addLayout(
            self._value_row("H. Cap.", self.heat_capacity_input, label_on_right=slider_on_right)
        )
        body_layout.addStretch()

        panel_layout = QHBoxLayout(self)
        panel_layout.setContentsMargins(0, 0, 0, 0)
        panel_layout.setSpacing(12)
        if slider_on_right:
            panel_layout.addLayout(body_layout, 1)
            panel_layout.addWidget(slider, alignment=Qt.AlignmentFlag.AlignHCenter)
        else:
            panel_layout.addWidget(slider, alignment=Qt.AlignmentFlag.AlignHCenter)
            panel_layout.addLayout(body_layout, 1)

        self.temperature_slider = slider
        self._show_temperature(initial_temperature)

    @staticmethod
    def _value_row(
        label_text: str,
        value_widget: QWidget,
        label_on_right: bool = False,
    ) -> QHBoxLayout:
        row = QHBoxLayout()
        label = QLabel(label_text)
        label.setMinimumWidth(48)
        if label_on_right:
            row.addWidget(value_widget, 1)
            row.addWidget(label)
        else:
            row.addWidget(label)
            row.addWidget(value_widget, 1)
        return row

    @staticmethod
    def _data_input(value: str) -> QLineEdit:
        field = QLineEdit(value)
        field.setAlignment(Qt.AlignmentFlag.AlignCenter)
        field.setMaximumWidth(130)
        return field

    def _show_temperature(self, value: int) -> None:
        self.temperature_value.setText(f"{value:.1f} °C")
        cold = QColor("#3478c8")
        hot = QColor("#ef2929")
        ratio = max(0.0, min(1.0, value / 250))
        color = QColor(
            round(cold.red() + (hot.red() - cold.red()) * ratio),
            round(cold.green() + (hot.green() - cold.green()) * ratio),
            round(cold.blue() + (hot.blue() - cold.blue()) * ratio),
        )
        light = color.lighter(140).name()
        dark = color.darker(135).name()
        self.body_block.setStyleSheet(
            "QFrame#bodyBlock {"
            f"background: qlineargradient(x1:0, y1:0, x2:1, y2:1,"
            f" stop:0 {light}, stop:1 {dark});"
            "border-radius: 5px;"
            "}"
        )
        self.temperature_changed.emit(float(value))


class TemperatureGraph(QWidget):
    def __init__(
        self,
        temperatures: tuple[float, float],
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self.temperatures = temperatures
        self.setMinimumSize(520, 340)

    def set_temperatures(self, left: float, right: float) -> None:
        self.temperatures = (left, right)
        self.update()

    def paintEvent(self, event: object) -> None:
        del event
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        plot = self.rect().adjusted(66, 24, -28, -58)

        painter.setPen(QPen(QColor("#cfd6df"), 1))
        for step in range(6):
            y = plot.top() + plot.height() * step / 5
            painter.drawLine(plot.left(), round(y), plot.right(), round(y))
            painter.setPen(QColor("#667085"))
            painter.drawText(
                4,
                round(y) - 9,
                52,
                18,
                Qt.AlignmentFlag.AlignRight,
                f"{250 - step * 50} °C",
            )
            painter.setPen(QPen(QColor("#cfd6df"), 1))

        maximum = 250.0
        bar_width = min(90, plot.width() // 4)
        for index, (name, temperature, color) in enumerate(
            (
                ("Body 1", self.temperatures[0], "#ff0000"),
                ("Body 2", self.temperatures[1], "#161616"),
            )
        ):
            center = plot.left() + plot.width() * (index + 1) / 3
            height = max(0, min(plot.height(), temperature / maximum * plot.height()))
            x = round(center - bar_width / 2)
            y = round(plot.bottom() - height)
            painter.fillRect(x, y, bar_width, round(height), QColor(color))
            painter.setPen(QColor("#344054"))
            painter.drawText(
                round(center - 55),
                plot.bottom() + 24,
                110,
                22,
                Qt.AlignmentFlag.AlignCenter,
                f"{name}: {temperature:.1f} °C",
            )

        painter.setPen(QColor("#344054"))
        painter.drawText(
            plot.left(),
            4,
            plot.width(),
            22,
            Qt.AlignmentFlag.AlignCenter,
            "Current body temperatures",
        )


class GraphWindow(QDialog):
    def __init__(
        self,
        temperatures: tuple[float, float],
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self.setWindowTitle("Temperature Graphs")
        self.resize(680, 460)
        layout = QVBoxLayout(self)
        self.graph = TemperatureGraph(temperatures, self)
        layout.addWidget(self.graph, 1)

    def set_temperatures(self, left: float, right: float) -> None:
        self.graph.set_temperatures(left, right)


class HeatTransferWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Heat Transfer")
        self.resize(960, 520)
        self.setMinimumSize(820, 500)
        self.about_window: AboutWindow | None = None
        self.graph_window: GraphWindow | None = None
        self.temperatures = [200.0, 0.0]

        central = QWidget()
        central.setObjectName("mainPage")
        self.setCentralWidget(central)
        page = QVBoxLayout(central)
        page.setContentsMargins(28, 22, 28, 22)
        page.setSpacing(24)

        header = QHBoxLayout()
        title = QLabel("Heat Transfer")
        title.setObjectName("windowTitle")
        header.addWidget(title)
        header.addStretch()
        about_button = QPushButton("About")
        about_button.setObjectName("utilityButton")
        about_button.clicked.connect(self.show_about)
        header.addWidget(about_button)
        page.addLayout(header)

        simulation = QHBoxLayout()
        simulation.setSpacing(18)
        self.left_body = BodyPanel("Body 1", 200)
        self.right_body = BodyPanel("Body 2", 0, slider_on_right=True)
        self.left_body.temperature_changed.connect(self._update_left_temperature)
        self.right_body.temperature_changed.connect(self._update_right_temperature)

        simulation.addWidget(self.left_body, 1)
        simulation.addWidget(self._create_center_controls())
        simulation.addWidget(self.right_body, 1)
        page.addLayout(simulation, 1)

        self.setStyleSheet(
            """
            QWidget#mainPage { background: #f0f0f0; color: #202020; }
            QLabel#windowTitle { font-size: 23px; font-weight: 600; }
            QLabel#temperatureValue {
                background: white;
                border: 1px solid #c9c9c9;
                border-radius: 4px;
                padding: 5px;
                min-width: 82px;
            }
            QLineEdit {
                background: white;
                border: 1px solid #c9c9c9;
                border-radius: 4px;
                padding: 5px;
                min-width: 82px;
            }
            QSlider::groove:vertical {
                width: 5px;
                background: #c9c9c9;
                border-radius: 2px;
            }
            QSlider::handle:vertical {
                height: 14px;
                margin: 0 -5px;
                border-radius: 3px;
                background: #36a9e1;
            }
            QPushButton {
                min-height: 34px;
                padding: 0 16px;
                border: 1px solid #aeb8c2;
                border-radius: 4px;
                background: #e8e8e8;
            }
            QPushButton:hover { background: #dedede; }
            QPushButton#startButton:checked {
                background: #ccebd2;
                border-color: #6aaf78;
            }
            QPushButton#utilityButton { background: #ffffff; }
            """
        )

    def _create_center_controls(self) -> QWidget:
        center = QWidget()
        center.setMinimumWidth(155)
        layout = QVBoxLayout(center)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(14)

        conductivity_label = QLabel("Conductivity")
        conductivity_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(conductivity_label)

        conductivity_row = QHBoxLayout()
        self.conductivity_input = QLineEdit("1.00")
        self.conductivity_input.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.conductivity_input.setMaximumWidth(100)
        conductivity_row.addStretch()
        conductivity_row.addWidget(self.conductivity_input)
        conductivity_row.addStretch()
        layout.addLayout(conductivity_row)

        units = QLabel("J/s°C")
        units.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(units)

        layout.addStretch(1)
        connector = QFrame()
        connector.setObjectName("conductor")
        connector.setFixedHeight(22)
        connector.setStyleSheet(
            "QFrame#conductor { background: #a9a9a9; border: 1px solid #8e8e8e; }"
        )
        layout.addWidget(connector)
        layout.addStretch(1)

        self.start_button = QPushButton("Start")
        self.start_button.setObjectName("startButton")
        self.start_button.setCheckable(True)
        self.start_button.toggled.connect(self._update_start_button)
        layout.addWidget(self.start_button)

        graphs_button = QPushButton("Graphs")
        graphs_button.clicked.connect(self.show_graphs)
        layout.addWidget(graphs_button)
        return center

    def _update_start_button(self, started: bool) -> None:
        self.start_button.setText("Stop" if started else "Start")

    def _update_left_temperature(self, value: float) -> None:
        self.temperatures[0] = value
        self._refresh_graph()

    def _update_right_temperature(self, value: float) -> None:
        self.temperatures[1] = value
        self._refresh_graph()

    def _refresh_graph(self) -> None:
        if self.graph_window is not None:
            self.graph_window.set_temperatures(*self.temperatures)

    def show_graphs(self) -> None:
        self.graph_window = GraphWindow(tuple(self.temperatures), self)
        self.graph_window.show()
        self.graph_window.raise_()
        self.graph_window.activateWindow()

    def show_about(self) -> None:
        if self.about_window is None:
            self.about_window = AboutWindow()
        self.about_window.show()
        self.about_window.raise_()
        self.about_window.activateWindow()


def main() -> None:
    app = QApplication(sys.argv)
    window = HeatTransferWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
