"""Simple graph window for the current body temperatures."""

import csv
import os
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from PySide6.QtCore import QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (
    QComboBox,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class GraphWindow(QWidget):
    def __init__(self, main_window=None):
        super().__init__()
        self.main_window = main_window
        self.setWindowTitle("Temperature Graphs")
        self.resize(960, 620)
        self.setMinimumSize(900, 560)
        self.setObjectName("graphWindow")
        self.samples = []
        self.plotted_curves = []
        self.started_at = None

        self.setStyleSheet(
            """
            QWidget#graphWindow {
                background-color: #eef2f7;
                color: #17243b;
            }
            QWidget#plotCard, QWidget#graphControlCard {
                background-color: #ffffff;
                border: 1px solid #dce3ec;
                border-radius: 18px;
            }
            QLabel#eyebrow, QLabel#cardKicker {
                color: #8996a9;
                font-size: 10px;
                font-weight: 700;
            }
            QLabel#pageTitle {
                color: #17243b;
                font-size: 24px;
                font-weight: 700;
            }
            QLabel#subtitle, QLabel#axisLabel {
                color: #78869c;
                font-size: 13px;
            }
            QLabel#hotBodyTag, QLabel#coldBodyTag {
                border-radius: 8px;
                padding: 6px 10px;
                font-size: 11px;
                font-weight: 700;
            }
            QLabel#hotBodyTag {
                color: #a95f43;
                background-color: #fff0e9;
            }
            QLabel#coldBodyTag {
                color: #3c789b;
                background-color: #edf5fb;
            }
            QLabel#statusLabel {
                color: #78869c;
                font-size: 12px;
            }
            QWidget#plotCanvas {
                background-color: #ffffff;
                border: none;
            }
            QPushButton {
                min-height: 44px;
                border: 1px solid #dce3ec;
                border-radius: 10px;
                background-color: #ffffff;
                color: #43536b;
                font-size: 13px;
                font-weight: 600;
            }
            QPushButton:hover {
                background-color: #f5f8fc;
                border: 1px solid #cbd6e5;
            }
            QPushButton#drawButton {
                border: none;
                background-color: #263d5b;
                color: #ffffff;
                font-weight: 700;
            }
            QPushButton#drawButton:hover {
                background-color: #324e70;
            }
            QComboBox {
                min-height: 36px;
                border: 1px solid #dce3ec;
                border-radius: 9px;
                background-color: #f7f9fc;
                color: #43536b;
                padding: 4px 10px;
                font-size: 13px;
            }
            """
        )

        self._create_layout()

    def _create_layout(self):
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(28, 28, 28, 28)
        main_layout.setSpacing(18)

        plot_card = QWidget()
        plot_card.setObjectName("plotCard")
        plot_layout = QVBoxLayout(plot_card)
        plot_layout.setContentsMargins(20, 20, 20, 20)
        plot_layout.setSpacing(10)

        eyebrow = QLabel("LIVE DATA")
        eyebrow.setObjectName("eyebrow")
        plot_layout.addWidget(eyebrow)

        title = QLabel("Body Temperatures")
        title.setObjectName("pageTitle")
        plot_layout.addWidget(title)

        subtitle = QLabel("Temperature vs. Time")
        subtitle.setObjectName("subtitle")
        plot_layout.addWidget(subtitle)
        self.plot_canvas = self._create_chart()
        plot_layout.addWidget(self.plot_canvas, 1)

        controls_card = QWidget()
        controls_card.setObjectName("graphControlCard")
        controls_card.setFixedWidth(260)
        controls_layout = QVBoxLayout(controls_card)
        controls_layout.setContentsMargins(20, 22, 20, 22)
        controls_layout.setSpacing(12)

        controls_title = QLabel("GRAPH CONTROLS")
        controls_title.setObjectName("cardKicker")
        controls_layout.addWidget(controls_title)

        hot_indicator = QLabel("BODY 01 · HOT")
        hot_indicator.setObjectName("hotBodyTag")
        controls_layout.addWidget(hot_indicator)

        cold_indicator = QLabel("BODY 02 · COLD")
        cold_indicator.setObjectName("coldBodyTag")
        controls_layout.addWidget(cold_indicator)

        body_label = QLabel("Body to plot")
        body_label.setObjectName("statusLabel")
        controls_layout.addWidget(body_label)

        self.body_selector = QComboBox()
        self.body_selector.addItems(["Body 1", "Body 2"])
        controls_layout.addWidget(self.body_selector)

        controls_layout.addStretch()

        self.draw_button = QPushButton("Draw")
        self.draw_button.setObjectName("drawButton")
        self.draw_button.clicked.connect(self._draw_graph)
        controls_layout.addWidget(self.draw_button)

        self.clear_button = QPushButton("Clear")
        self.clear_button.clicked.connect(self._clear_graph)
        controls_layout.addWidget(self.clear_button)

        self.export_button = QPushButton("Export to CSV")
        self.export_button.clicked.connect(self._export_to_csv)
        controls_layout.addWidget(self.export_button)

        self.status_label = QLabel()
        self.status_label.setObjectName("statusLabel")
        self.status_label.setWordWrap(True)
        if self.main_window is None:
            self.status_label.setText("Main window data is not available.")
        else:
            self.status_label.setText("Press Draw to record temperatures.")
        controls_layout.addWidget(self.status_label)

        main_layout.addWidget(plot_card, 1)
        main_layout.addWidget(controls_card)

    def _create_chart(self):
        self.figure = Figure(figsize=(7, 4), facecolor="#ffffff")
        self.axes = self.figure.add_subplot(111)
        self.axes.set_facecolor("#ffffff")
        self.axes.set_xlabel("Time (s)")
        self.axes.set_ylabel("Temperature (°C)")
        self.axes.set_xlim(0, 10)
        self.axes.set_ylim(0, 200)
        self.axes.grid(True, color="#e7ecf3")

        self.figure.tight_layout()

        canvas = FigureCanvas(self.figure)
        canvas.setObjectName("plotCanvas")
        canvas.setMinimumHeight(340)
        return canvas

    def _draw_graph(self):
        if self.main_window is None:
            self.status_label.setText("Main window data is not available.")
            return

        self.samples = []
        time_history = self.main_window.time_history
        body1_history = self.main_window.body1_temp_history
        body2_history = self.main_window.body2_temp_history

        for index in range(len(time_history)):
            elapsed = time_history[index]
            hot_value = body1_history[index]
            cold_value = body2_history[index]
            self.samples.append((elapsed, hot_value, cold_value))

        if not self.samples:
            self.status_label.setText("No simulation history to draw.")
            return

        times = [sample[0] for sample in self.samples]
        selected_body = self.body_selector.currentText()
        if selected_body == "Body 1":
            temperatures = [sample[1] for sample in self.samples]
            color = "#df624d"
        else:
            temperatures = [sample[2] for sample in self.samples]
            color = "#438fbd"

        legend_label = selected_body
        for plotted_curve in self.plotted_curves:
            if plotted_curve.get_label() == selected_body:
                legend_label = "_nolegend_"
                break

        curve, = self.axes.plot(
            times,
            temperatures,
            color=color,
            marker="o",
            label=legend_label,
        )
        self.plotted_curves.append(curve)
        self.axes.legend(frameon=False)
        elapsed = times[-1]
        self.axes.set_xlim(0, max(10, elapsed))
        self.plot_canvas.draw_idle()
        self.status_label.setText(
            "Displayed " + str(len(self.samples)) + " samples."
        )

    def _clear_graph(self):
        if self.main_window is None:
            self.status_label.setText("Main window data is not available.")
            return

        self.samples.clear()
        for curve in self.plotted_curves:
            curve.remove()
        self.plotted_curves.clear()
        legend = self.axes.get_legend()
        if legend is not None:
            legend.remove()
        self.started_at = None
        self.main_window.time_history.clear()
        self.main_window.body1_temp_history.clear()
        self.main_window.body2_temp_history.clear()
        self.axes.set_xlim(0, 10)
        self.plot_canvas.draw_idle()
        self.status_label.setText("Graph cleared.")

    def _export_to_csv(self):
        if self.main_window is None:
            self.status_label.setText("Main window data is not available.")
            return

        time_history = self.main_window.time_history
        body1_history = self.main_window.body1_temp_history
        body2_history = self.main_window.body2_temp_history
        if not time_history:
            self.status_label.setText("No simulation history to export.")
            return

        try:
            with open(
                "temperature_data.csv", "w", newline="", encoding="utf-8"
            ) as data_file:
                writer = csv.writer(data_file)
                writer.writerow(("Time_s", "Body_1_C", "Body_2_C"))
                for index in range(len(time_history)):
                    writer.writerow(
                        (
                            round(time_history[index], 3),
                            body1_history[index],
                            body2_history[index],
                        )
                    )
        except OSError as error:
            self.status_label.setText("CSV export failed: " + str(error))
        else:
            file_path = os.path.abspath("temperature_data.csv")
            if QDesktopServices.openUrl(QUrl.fromLocalFile(file_path)):
                self.status_label.setText(
                    "Saved and opened temperature_data.csv."
                )
            else:
                self.status_label.setText(
                    "Saved temperature_data.csv, but it could not be opened."
                )
