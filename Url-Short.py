import sys
import re
import json
import urllib.request
import urllib.parse
import urllib.error
from typing import Optional

from PySide6.QtCore import (
    Qt, QThread, Signal, QObject, QSettings, QSize,
)
from PySide6.QtGui import (
    QAction, QKeySequence, QFont,
)
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QTextEdit, QLineEdit, QProgressBar,
    QMessageBox, QStatusBar, QMenuBar, QMenu, QSizePolicy,
    QStyleFactory, QGroupBox, QFrame, QToolBar, QApplication as QApp,
)

ORGANIZATION_NAME = "Danrex"
APPLICATION_NAME = "Danrex Short"
APPLICATION_VERSION = "2.0.0"

ACCENT_COLOR = "#0078D4"
FONT_FAMILY = "Segoe UI"
MONOSPACE_FONT = "Consolas"
BASE_FONT_SIZE = 9

DARK_STYLE = f"""
QWidget {{
    font-family: "{FONT_FAMILY}";
    font-size: {BASE_FONT_SIZE}pt;
    color: #cccccc;
}}
QMainWindow, QDialog {{
    background-color: #1e1e1e;
}}
QMenuBar {{
    background-color: #2d2d2d;
    color: #cccccc;
    border-bottom: 1px solid #3e3e3e;
    padding: 0;
    spacing: 0;
}}
QMenuBar::item {{
    padding: 5px 10px;
    background: transparent;
}}
QMenuBar::item:selected {{
    background-color: #3e3e3e;
}}
QMenuBar::item:pressed {{
    background-color: #094771;
}}
QMenu {{
    background-color: #2d2d2d;
    color: #cccccc;
    border: 1px solid #3e3e3e;
    padding: 2px;
}}
QMenu::item {{
    padding: 5px 28px 5px 18px;
}}
QMenu::item:selected {{
    background-color: #094771;
    color: #ffffff;
}}
QMenu::separator {{
    height: 1px;
    background: #3e3e3e;
    margin: 3px 8px;
}}
QToolBar {{
    background-color: #252526;
    border-bottom: 1px solid #3e3e3e;
    spacing: 2px;
    padding: 2px 4px;
}}
QToolBar::separator {{
    width: 1px;
    background: #3e3e3e;
    margin: 3px 3px;
}}
QToolButton {{
    background-color: transparent;
    color: #cccccc;
    border: none;
    padding: 4px 10px;
    margin: 1px;
}}
QToolButton:hover {{
    background-color: #3e3e3e;
}}
QToolButton:pressed {{
    background-color: #094771;
}}
QGroupBox {{
    color: #cccccc;
    font-weight: bold;
    border: 1px solid #3e3e3e;
    background-color: #252526;
    margin-top: 14px;
    padding-top: 14px;
}}
QGroupBox::title {{
    subcontrol-origin: margin;
    subcontrol-position: top left;
    left: 10px;
    top: 0px;
    padding: 0 4px;
    color: #8fc9ff;
    background-color: #252526;
}}
QTextEdit, QLineEdit {{
    background-color: #1e1e1e;
    color: #cccccc;
    border: 1px solid #3e3e3e;
    padding: 8px;
    font-family: "{MONOSPACE_FONT}";
    font-size: {BASE_FONT_SIZE}pt;
    selection-background-color: #094771;
}}
QTextEdit:focus, QLineEdit:focus {{
    border-color: {ACCENT_COLOR};
}}
QPushButton {{
    background-color: #3a3a3a;
    color: #cccccc;
    border: 1px solid #555555;
    padding: 6px 16px;
    min-height: 24px;
}}
QPushButton:hover {{
    background-color: #4a4a4a;
    border-color: #666666;
}}
QPushButton:pressed {{
    background-color: #2a2a2a;
}}
QPushButton:disabled {{
    background-color: #2d2d2d;
    color: #555555;
    border-color: #3a3a3a;
}}
QPushButton#AccentButton {{
    background-color: {ACCENT_COLOR};
    color: #ffffff;
    border: none;
    font-weight: bold;
    padding: 8px 20px;
    min-height: 28px;
}}
QPushButton#AccentButton:hover {{
    background-color: #1a8ad4;
}}
QPushButton#AccentButton:pressed {{
    background-color: #006cbe;
}}
QPushButton#AccentButton:disabled {{
    background-color: #2a4a6a;
    color: #666666;
}}
QProgressBar {{
    border: none;
    background-color: #3a3a3a;
    height: 4px;
    min-height: 4px;
    max-height: 4px;
    text-align: center;
}}
QProgressBar::chunk {{
    background-color: {ACCENT_COLOR};
}}
QStatusBar {{
    background-color: #2d2d2d;
    color: #cccccc;
    border-top: 1px solid #3e3e3e;
    padding: 0 8px;
    min-height: 20px;
    max-height: 20px;
}}
QStatusBar::item {{
    border: none;
}}
QStatusBar QLabel {{
    color: #cccccc;
    font-size: 8pt;
    padding: 0;
    background: transparent;
}}
QLabel {{
    color: #cccccc;
    background: transparent;
}}
QLabel#TitleLabel {{
    font-size: 16pt;
    font-weight: 300;
    color: #e0e0e0;
}}
QLabel#SubtitleLabel {{
    font-size: 8pt;
    color: #888888;
}}
QLabel#ResultLabel {{
    font-family: "{MONOSPACE_FONT}";
    font-size: 10pt;
    color: {ACCENT_COLOR};
    padding: 8px;
    background-color: #1e1e1e;
    border: 1px solid #3e3e3e;
}}
QLabel#CharCountLabel {{
    font-size: 8pt;
    color: #888888;
}}
QFrame#TopLine {{
    background-color: {ACCENT_COLOR};
    max-height: 3px;
}}
"""

LIGHT_STYLE = f"""
QWidget {{
    font-family: "{FONT_FAMILY}";
    font-size: {BASE_FONT_SIZE}pt;
    color: #1e1e1e;
}}
QMainWindow, QDialog {{
    background-color: #f0f0f0;
}}
QMenuBar {{
    background-color: #ffffff;
    color: #1e1e1e;
    border-bottom: 1px solid #d0d0d0;
    padding: 0;
    spacing: 0;
}}
QMenuBar::item {{
    padding: 5px 10px;
    background: transparent;
}}
QMenuBar::item:selected {{
    background-color: #e5e5e5;
}}
QMenuBar::item:pressed {{
    background-color: #cce4f7;
}}
QMenu {{
    background-color: #ffffff;
    color: #1e1e1e;
    border: 1px solid #c0c0c0;
    padding: 2px;
}}
QMenu::item {{
    padding: 5px 28px 5px 18px;
}}
QMenu::item:selected {{
    background-color: #cce4f7;
    color: #1e1e1e;
}}
QMenu::separator {{
    height: 1px;
    background: #e0e0e0;
    margin: 3px 8px;
}}
QToolBar {{
    background-color: #fafafa;
    border-bottom: 1px solid #d0d0d0;
    spacing: 2px;
    padding: 2px 4px;
}}
QToolBar::separator {{
    width: 1px;
    background: #d0d0d0;
    margin: 3px 3px;
}}
QToolButton {{
    background-color: transparent;
    color: #1e1e1e;
    border: none;
    padding: 4px 10px;
    margin: 1px;
}}
QToolButton:hover {{
    background-color: #e5e5e5;
}}
QToolButton:pressed {{
    background-color: #cce4f7;
}}
QGroupBox {{
    color: #1e1e1e;
    font-weight: bold;
    border: 1px solid #c8c8c8;
    background-color: #ffffff;
    margin-top: 14px;
    padding-top: 14px;
}}
QGroupBox::title {{
    subcontrol-origin: margin;
    subcontrol-position: top left;
    left: 10px;
    top: 0px;
    padding: 0 4px;
    color: {ACCENT_COLOR};
    background-color: #ffffff;
}}
QTextEdit, QLineEdit {{
    background-color: #ffffff;
    color: #1e1e1e;
    border: 1px solid #adadad;
    padding: 8px;
    font-family: "{MONOSPACE_FONT}";
    font-size: {BASE_FONT_SIZE}pt;
    selection-background-color: #cce4f7;
}}
QTextEdit:focus, QLineEdit:focus {{
    border-color: {ACCENT_COLOR};
}}
QPushButton {{
    background-color: #ffffff;
    color: #1e1e1e;
    border: 1px solid #adadad;
    padding: 6px 16px;
    min-height: 24px;
}}
QPushButton:hover {{
    background-color: #e9e9e9;
    border-color: #999999;
}}
QPushButton:pressed {{
    background-color: #d9d9d9;
}}
QPushButton:disabled {{
    background-color: #f5f5f5;
    color: #aaaaaa;
    border-color: #d0d0d0;
}}
QPushButton#AccentButton {{
    background-color: {ACCENT_COLOR};
    color: #ffffff;
    border: none;
    font-weight: bold;
    padding: 8px 20px;
    min-height: 28px;
}}
QPushButton#AccentButton:hover {{
    background-color: #1a8ad4;
}}
QPushButton#AccentButton:pressed {{
    background-color: #006cbe;
}}
QPushButton#AccentButton:disabled {{
    background-color: #a8cce8;
    color: #ffffff;
}}
QProgressBar {{
    border: none;
    background-color: #e0e0e0;
    height: 4px;
    min-height: 4px;
    max-height: 4px;
    text-align: center;
}}
QProgressBar::chunk {{
    background-color: {ACCENT_COLOR};
}}
QStatusBar {{
    background-color: #ffffff;
    color: #1e1e1e;
    border-top: 1px solid #d0d0d0;
    padding: 0 8px;
    min-height: 20px;
    max-height: 20px;
}}
QStatusBar::item {{
    border: none;
}}
QStatusBar QLabel {{
    color: #1e1e1e;
    font-size: 8pt;
    padding: 0;
    background: transparent;
}}
QLabel {{
    color: #1e1e1e;
    background: transparent;
}}
QLabel#TitleLabel {{
    font-size: 16pt;
    font-weight: 300;
    color: #1e1e1e;
}}
QLabel#SubtitleLabel {{
    font-size: 8pt;
    color: #888888;
}}
QLabel#ResultLabel {{
    font-family: "{MONOSPACE_FONT}";
    font-size: 10pt;
    color: {ACCENT_COLOR};
    padding: 8px;
    background-color: #ffffff;
    border: 1px solid #adadad;
}}
QLabel#CharCountLabel {{
    font-size: 8pt;
    color: #888888;
}}
QFrame#TopLine {{
    background-color: {ACCENT_COLOR};
    max-height: 3px;
}}
"""


class UrlShortenerLogic(QObject):
    shortening_finished = Signal(str, str)
    error_occurred = Signal(str)

    def __init__(self) -> None:
        super().__init__()
        self._active = False

    @property
    def is_shortening(self) -> bool:
        return self._active

    @staticmethod
    def is_valid_url(url: str) -> bool:
        if not url:
            return False
        pattern = re.compile(
            r'^https?://(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,6}\.?|localhost|\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})(?::\d+)?(?:/?|[/?]\S+)$',
            re.IGNORECASE,
        )
        return bool(pattern.match(url))

    def shorten_vkcc(self, long_url: str) -> str:
        api_url = "https://vk.cc/api/v1/shorten"
        data = urllib.parse.urlencode({'url': long_url, 'private': 0}).encode('utf-8')
        req = urllib.request.Request(api_url, data=data, method='POST')
        req.add_header('Content-Type', 'application/x-www-form-urlencoded')
        req.add_header('User-Agent', 'Mozilla/5.0')
        with urllib.request.urlopen(req, timeout=10) as response:
            result = json.loads(response.read().decode('utf-8'))
            if result.get('short_url'):
                return result['short_url']
            raise Exception("API vk.cc returned error")

    def shorten_clckru(self, long_url: str) -> str:
        api_url = "https://clck.ru/--"
        data = urllib.parse.urlencode({'url': long_url}).encode('utf-8')
        req = urllib.request.Request(api_url, data=data, method='POST')
        req.add_header('Content-Type', 'application/x-www-form-urlencoded')
        req.add_header('User-Agent', 'Mozilla/5.0')
        with urllib.request.urlopen(req, timeout=10) as response:
            short_url = response.read().decode('utf-8').strip()
            if short_url.startswith('http'):
                return short_url
            raise Exception("Invalid response from server")

    def shorten_url(self, long_url: str) -> None:
        self._active = True
        try:
            try:
                short_url = self.shorten_vkcc(long_url)
                api_used = "vk.cc"
            except Exception:
                short_url = self.shorten_clckru(long_url)
                api_used = "clck.ru"
            self.shortening_finished.emit(short_url, api_used)
        except Exception as e:
            self.error_occurred.emit(str(e))
        finally:
            self._active = False


class ShortenWorker(QThread):
    shortening_finished = Signal(str, str)
    error_occurred = Signal(str)

    def __init__(self, logic: UrlShortenerLogic, long_url: str) -> None:
        super().__init__()
        self.logic = logic
        self.long_url = long_url
        self.logic.shortening_finished.connect(self.shortening_finished)
        self.logic.error_occurred.connect(self.error_occurred)

    def run(self) -> None:
        self.logic.shorten_url(self.long_url)


class ThemeController:
    LIGHT = "light"
    DARK = "dark"
    SYSTEM = "system"

    @staticmethod
    def _is_system_dark() -> bool:
        if sys.platform != "win32":
            return False
        try:
            import winreg
            key = winreg.OpenKey(
                winreg.HKEY_CURRENT_USER,
                r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize",
            )
            value, _ = winreg.QueryValueEx(key, "AppsUseLightTheme")
            winreg.CloseKey(key)
            return value == 0
        except Exception:
            return False

    @staticmethod
    def apply_theme(app: QApplication, theme_name: str) -> None:
        if theme_name == ThemeController.DARK:
            app.setStyleSheet(DARK_STYLE)
        elif theme_name == ThemeController.LIGHT:
            app.setStyleSheet(LIGHT_STYLE)
        else:
            sheet = DARK_STYLE if ThemeController._is_system_dark() else LIGHT_STYLE
            app.setStyleSheet(sheet)


class DanrexShortWindow(QMainWindow):

    def __init__(self) -> None:
        super().__init__()
        self.qsettings = QSettings(ORGANIZATION_NAME, APPLICATION_NAME)
        self.logic = UrlShortenerLogic()
        self.worker: Optional[ShortenWorker] = None
        self.short_url: str = ""
        self.theme: str = self.qsettings.value("theme", ThemeController.SYSTEM)

        self.setWindowTitle(APPLICATION_NAME)
        self.setMinimumSize(600, 500)

        self._build_actions()
        self._build_menubar()
        self._build_central()
        self._build_statusbar()

        self._restore_geometry()
        self._apply_theme()
        self._sync_theme_actions()

    def _build_actions(self) -> None:
        self.act_shorten = QAction("&Сократить", self)
        self.act_shorten.setShortcut(QKeySequence("Ctrl+Return"))
        self.act_shorten.setStatusTip("Сократить ссылку (Ctrl+Enter)")
        self.act_shorten.triggered.connect(self._do_shorten)

        self.act_copy = QAction("&Копировать", self)
        self.act_copy.setShortcut(QKeySequence("Ctrl+C"))
        self.act_copy.setStatusTip("Копировать сокращённую ссылку (Ctrl+C)")
        self.act_copy.triggered.connect(self._do_copy)
        self.act_copy.setEnabled(False)

        self.act_clear = QAction("&Очистить", self)
        self.act_clear.setShortcut(QKeySequence("Ctrl+L"))
        self.act_clear.setStatusTip("Очистить все поля (Ctrl+L)")
        self.act_clear.triggered.connect(self._do_clear)

        self.act_exit = QAction("&Выход", self)
        self.act_exit.setShortcut(QKeySequence("Alt+F4"))
        self.act_exit.triggered.connect(self.close)

        self.act_light = QAction("&Светлая", self, checkable=True)
        self.act_dark = QAction("&Тёмная", self, checkable=True)
        self.act_system = QAction("&Системная", self, checkable=True)
        self.act_light.triggered.connect(lambda: self._change_theme(ThemeController.LIGHT))
        self.act_dark.triggered.connect(lambda: self._change_theme(ThemeController.DARK))
        self.act_system.triggered.connect(lambda: self._change_theme(ThemeController.SYSTEM))

        self.act_about = QAction("&О программе...", self)
        self.act_about.triggered.connect(self._do_about)

    def _build_menubar(self) -> None:
        mb = self.menuBar()

        m_file = mb.addMenu("&Файл")
        m_file.addAction(self.act_shorten)
        m_file.addAction(self.act_copy)
        m_file.addAction(self.act_clear)
        m_file.addSeparator()
        m_file.addAction(self.act_exit)

        m_view = mb.addMenu("&Вид")
        m_theme = m_view.addMenu("&Тема")
        m_theme.addAction(self.act_light)
        m_theme.addAction(self.act_dark)
        m_theme.addAction(self.act_system)

        m_help = mb.addMenu("&Справка")
        m_help.addAction(self.act_about)

    def _build_central(self) -> None:
        root = QWidget()
        self.setCentralWidget(root)

        layout = QVBoxLayout(root)
        layout.setContentsMargins(24, 16, 24, 16)
        layout.setSpacing(12)

        top_line = QFrame()
        top_line.setObjectName("TopLine")
        layout.addWidget(top_line)

        title_label = QLabel(APPLICATION_NAME)
        title_label.setObjectName("TitleLabel")
        layout.addWidget(title_label)

        subtitle_label = QLabel("Профессиональный сокращатель ссылок")
        subtitle_label.setObjectName("SubtitleLabel")
        layout.addWidget(subtitle_label)

        input_group = QGroupBox("Исходная ссылка")
        input_layout = QVBoxLayout(input_group)
        input_layout.setContentsMargins(10, 18, 10, 10)
        input_layout.setSpacing(6)

        self.url_input = QTextEdit()
        self.url_input.setPlaceholderText("Введите длинную ссылку...")
        self.url_input.setMaximumHeight(90)
        self.url_input.textChanged.connect(self._update_char_count)
        input_layout.addWidget(self.url_input)

        self.char_count_label = QLabel("0 символов")
        self.char_count_label.setObjectName("CharCountLabel")
        self.char_count_label.setAlignment(Qt.AlignRight)
        input_layout.addWidget(self.char_count_label)

        layout.addWidget(input_group)

        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(8)

        self.shorten_button = QPushButton("Сократить ссылку")
        self.shorten_button.setObjectName("AccentButton")
        self.shorten_button.clicked.connect(self._do_shorten)
        buttons_layout.addWidget(self.shorten_button, stretch=1)

        self.clear_button = QPushButton("Очистить")
        self.clear_button.clicked.connect(self._do_clear)
        buttons_layout.addWidget(self.clear_button, stretch=1)

        layout.addLayout(buttons_layout)

        result_group = QGroupBox("Результат")
        result_layout = QVBoxLayout(result_group)
        result_layout.setContentsMargins(10, 18, 10, 10)
        result_layout.setSpacing(6)

        self.result_label = QLabel("")
        self.result_label.setObjectName("ResultLabel")
        self.result_label.setMinimumHeight(36)
        self.result_label.setTextInteractionFlags(Qt.TextSelectableByMouse)
        result_layout.addWidget(self.result_label)

        self.copy_button = QPushButton("Копировать в буфер обмена")
        self.copy_button.setEnabled(False)
        self.copy_button.clicked.connect(self._do_copy)
        result_layout.addWidget(self.copy_button)

        layout.addWidget(result_group)

        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 0)
        self.progress_bar.setTextVisible(False)
        self.progress_bar.setFixedHeight(4)
        self.progress_bar.hide()
        layout.addWidget(self.progress_bar)

        layout.addStretch()

        info_layout = QHBoxLayout()
        api_label = QLabel("API: vk.cc • clck.ru")
        api_label.setObjectName("SubtitleLabel")
        info_layout.addWidget(api_label)

        info_layout.addStretch()

        version_label = QLabel(f"v{APPLICATION_VERSION}")
        version_label.setObjectName("SubtitleLabel")
        info_layout.addWidget(version_label)

        layout.addLayout(info_layout)

    def _build_statusbar(self) -> None:
        sb = QStatusBar()
        self.setStatusBar(sb)
        self.status_label = QLabel("")
        sb.addWidget(self.status_label, 1)

    def _restore_geometry(self) -> None:
        geom = self.qsettings.value("geometry")
        maximized = self.qsettings.value("maximized", False, type=bool)
        if geom:
            self.restoreGeometry(geom)
        else:
            self.resize(640, 560)
            self._center_on_screen()
        if maximized:
            self.showMaximized()

    def _center_on_screen(self) -> None:
        screen = QApplication.primaryScreen()
        if screen:
            center = screen.availableGeometry().center()
            fg = self.frameGeometry()
            fg.moveCenter(center)
            self.move(fg.topLeft())

    def _apply_theme(self) -> None:
        app = QApplication.instance()
        if app:
            ThemeController.apply_theme(app, self.theme)

    def _sync_theme_actions(self) -> None:
        self.act_light.setChecked(self.theme == ThemeController.LIGHT)
        self.act_dark.setChecked(self.theme == ThemeController.DARK)
        self.act_system.setChecked(self.theme == ThemeController.SYSTEM)

    def _change_theme(self, theme: str) -> None:
        self.theme = theme
        self.qsettings.setValue("theme", theme)
        self._apply_theme()
        self._sync_theme_actions()

    def _update_char_count(self) -> None:
        text = self.url_input.toPlainText().strip()
        count = len(text)
        self.char_count_label.setText(f"{count} символов")

    def _set_busy(self, busy: bool) -> None:
        self.shorten_button.setEnabled(not busy)
        self.clear_button.setEnabled(not busy)
        self.act_shorten.setEnabled(not busy)
        self.progress_bar.setVisible(busy)

    def _do_shorten(self) -> None:
        if self.logic.is_shortening:
            return

        long_url = self.url_input.toPlainText().strip()
        if not long_url:
            QMessageBox.warning(self, "Предупреждение", "Введите ссылку для сокращения.")
            return

        if not self.logic.is_valid_url(long_url):
            QMessageBox.critical(
                self, "Ошибка",
                "Введите корректную ссылку.\nПример: https://example.com",
            )
            return

        self._set_busy(True)
        self.status_label.setText("Сокращаем ссылку...")

        self.worker = ShortenWorker(self.logic, long_url)
        self.worker.shortening_finished.connect(self._on_finished)
        self.worker.error_occurred.connect(self._on_error)
        self.worker.start()

    def _on_finished(self, short_url: str, api_used: str) -> None:
        self._set_busy(False)
        self.short_url = short_url
        self.result_label.setText(short_url)
        self.copy_button.setEnabled(True)
        self.act_copy.setEnabled(True)
        self.status_label.setText(f"Ссылка сокращена (API: {api_used})")
        self._copy_to_clipboard()

    def _on_error(self, message: str) -> None:
        self._set_busy(False)
        self.status_label.setText(f"Ошибка: {message}")
        QMessageBox.critical(self, "Ошибка", f"Не удалось сократить ссылку:\n{message}")

    def _do_copy(self) -> None:
        if not self.short_url:
            return
        self._copy_to_clipboard()
        self.status_label.setText("Ссылка скопирована в буфер обмена")

    def _copy_to_clipboard(self) -> None:
        clipboard = QApplication.clipboard()
        clipboard.setText(self.short_url)

    def _do_clear(self) -> None:
        self.url_input.clear()
        self.result_label.setText("")
        self.short_url = ""
        self.copy_button.setEnabled(False)
        self.act_copy.setEnabled(False)
        self._update_char_count()
        self.status_label.setText("")

    def _do_about(self) -> None:
        QMessageBox.about(
            self,
            f"О программе {APPLICATION_NAME}",
            f"{APPLICATION_NAME}  {APPLICATION_VERSION}\n\n"
            "Профессиональная утилита для сокращения ссылок.\n"
            "Поддержка API: vk.cc, clck.ru\n\n"
            "© 2026 Danrex Corp",
        )

    def closeEvent(self, event) -> None:
        self.qsettings.setValue("geometry", self.saveGeometry())
        self.qsettings.setValue("maximized", self.isMaximized())
        event.accept()


def main() -> None:
    app = QApplication(sys.argv)
    app.setOrganizationName(ORGANIZATION_NAME)
    app.setApplicationName(APPLICATION_NAME)
    if sys.platform == "win32":
        app.setStyle(QStyleFactory.create("windowsvista"))
    else:
        app.setStyle(QStyleFactory.create("Fusion"))
    app.setFont(QFont(FONT_FAMILY, BASE_FONT_SIZE))
    window = DanrexShortWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
