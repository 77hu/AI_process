import sys
import json
import os
from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QGroupBox, QLabel, QLineEdit, QTextEdit, QComboBox, QPushButton,
    QScrollArea, QStatusBar, QFrame, QSizePolicy
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QColor, QPalette


# ======================================================================
#  样式常量
# ======================================================================
class Style:
    COLOR_PRIMARY = "#4A90D9"
    COLOR_SUCCESS = "#16A34A"
    COLOR_SUCCESS_H = "#15803D"
    COLOR_SUCCESS_P = "#14532D"
    COLOR_WARNING = "#EA580C"
    COLOR_DANGER  = "#DC2626"
    COLOR_BG      = "#F5F6FA"
    COLOR_SECTION = "#FFFFFF"
    COLOR_BORDER  = "#DDE1E7"
    COLOR_TEXT    = "#1F2937"
    COLOR_SUB     = "#6B7280"
    FONT_BODY     = QFont("Microsoft YaHei", 9)
    FONT_LABEL    = QFont("Microsoft YaHei", 9)
    FONT_SECTION  = QFont("Microsoft YaHei", 10, QFont.Bold)
    FONT_TITLE    = QFont("Microsoft YaHei", 14, QFont.Bold)
    FONT_BUTTON   = QFont("Microsoft YaHei", 9, QFont.Bold)


# ======================================================================
#  通用控件工厂
# ======================================================================
def section(title: str) -> QGroupBox:
    g = QGroupBox(title)
    g.setFont(Style.FONT_SECTION)
    g.setStyleSheet(
        f"QGroupBox {{ "
        f"  background: {Style.COLOR_SECTION}; "
        f"  border: 1px solid {Style.COLOR_BORDER}; "
        f"  border-radius: 8px; "
        f"  margin-top: 12px; "
        f"  padding-top: 18px; "
        f"}} "
        f"QGroupBox::title {{ "
        f"  color: {Style.COLOR_PRIMARY}; "
        f"  padding: 0 8px; "
        f"}} "
    )
    return g


def label(text: str, sub=False) -> QLabel:
    lbl = QLabel(text)
    lbl.setFont(Style.FONT_BODY)
    if sub:
        lbl.setStyleSheet(f"color: {Style.COLOR_SUB};")
    return lbl


def line(placeholder="") -> QLineEdit:
    e = QLineEdit()
    e.setFont(Style.FONT_BODY)
    e.setStyleSheet(
        "QLineEdit { "
        "  border: 1px solid #CDD5E0; "
        "  border-radius: 4px; "
        "  padding: 6px 8px; "
        "  background: #FFF; "
        "  font-family: 'Microsoft YaHei'; "
        "  font-size: 9pt; "
        "}"
        "QLineEdit:focus { "
        "  border-color: #4A90D9; "
        "}"
    )
    if placeholder:
        e.setPlaceholderText(placeholder)
    return e


def text_area(rows: int = 2) -> QTextEdit:
    t = QTextEdit()
    t.setFont(Style.FONT_BODY)
    t.setStyleSheet(
        "QTextEdit { "
        "  border: 1px solid #CDD5E0; "
        "  border-radius: 4px; "
        "  padding: 6px 8px; "
        "  background: #FFF; "
        "  font-family: 'Microsoft YaHei'; "
        "  font-size: 9pt; "
        "}"
        "QTextEdit:focus { "
        "  border-color: #4A90D9; "
        "}"
    )
    t.setLineWrapMode(QTextEdit.WidgetWidth)
    estimated_h = rows * 22 + 24
    t.setMinimumHeight(estimated_h)
    return t


def combo(items: list) -> QComboBox:
    c = QComboBox()
    c.addItems(items)
    c.setFont(QFont("Microsoft YaHei", 9, QFont.Bold))
    c.setStyleSheet(
        "QComboBox { "
        "  border: 1px solid #CDD5E0; "
        "  border-radius: 4px; "
        "  padding: 5px 8px; "
        "  background: #FFF; "
        "  color: #1F2937; "
        "  min-width: 120px; "
        "  font-family: 'Microsoft YaHei'; "
        "  font-size: 9pt; "
        "  font-weight: bold; "
        "} "
        "QComboBox::drop-down { border: none; width: 28px; } "
        "QComboBox:focus { border-color: #4A90D9; } "
        "QComboBox:hover { border-color: #4A90D9; background: #F0F7FF; } "
        "QComboBox QAbstractItemView { "
        "  border: 1px solid #CDD5E0; "
        "  selection-background-color: #4A90D9; "
        "  selection-color: #FFFFFF; "
        "  background-color: #FFFFFF; "
        "  color: #1F2937; "
        "  outline: none; "
        "} "
    )
    return c


def btn(text: str, color=None, bold=False) -> QPushButton:
    b = QPushButton(text)
    b.setFont(Style.FONT_BUTTON)
    if bold:
        b.setFont(QFont("Microsoft YaHei", 9, QFont.Bold))
    bg = color or Style.COLOR_PRIMARY
    b.setStyleSheet(
        f"QPushButton {{ "
        f"  background: {bg}; "
        f"  color: #FFFFFF; "
        f"  border: none; "
        f"  border-radius: 4px; "
        f"  padding: 6px 18px; "
        f"  min-width: 80px; "
        "  font-family: 'Microsoft YaHei'; "
        "  font-size: 9pt; "
        "  font-weight: bold; "
        f"}} "
        f"QPushButton:hover {{ "
        f"  background: #FFFFFF; "
        f"  color: {bg}; "
        f"  border: 2px solid {bg}; "
        f"}} "
        f"QPushButton:pressed {{ "
        f"  background: {bg}BB; "
        f"  color: #FFFFFF; "
        f"  border: none; "
        f"}} "
    )
    b.setCursor(Qt.PointingHandCursor)
    return b


def h_separator() -> QFrame:
    f = QFrame()
    f.setFrameShape(QFrame.HLine)
    f.setStyleSheet(f"background: {Style.COLOR_BORDER}; max-height: 1px;")
    return f


# ======================================================================
#  主窗口
# ======================================================================
class MainWindow(QMainWindow):
    """亚马迹多语言Listing生成器 v6.0"""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("亚马迹多语言Listing生成器 v6.0")
        self.setMinimumSize(1050, 900)
        self.resize(1050, 900)
        self._build_ui()
        self._load_config()

    def _load_config(self):
        config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "config.json")
        if os.path.exists(config_path):
            with open(config_path, "r", encoding="utf-8") as f:
                cfg = json.load(f)
            if cfg.get("api_key"):
                self.edit_api_key.setText(cfg["api_key"])
            if cfg.get("endpoint_url"):
                self.edit_endpoint.setText(cfg["endpoint_url"])
            if cfg.get("model"):
                self.edit_model.setText(cfg["model"])

    # ------------------------------------------------------------------
    #  UI 构建
    # ------------------------------------------------------------------
    def _build_ui(self):
        central = QWidget()
        self.setCentralWidget(central)

        scroll = QScrollArea(widgetResizable=True)
        scroll.setFrameShape(QFrame.NoFrame)

        body = QWidget()
        body_layout = QVBoxLayout(body)
        body_layout.setSpacing(10)
        body_layout.setContentsMargins(14, 14, 14, 14)

        # ---- 标题栏 ----
        body_layout.addWidget(self._title_bar())

        body_layout.addWidget(self._section_ai_interface())
        body_layout.addWidget(self._section_control_bar())
        body_layout.addWidget(self._section_product_info())
        body_layout.addWidget(self._section_keyword_data())
        body_layout.addWidget(self._section_sensitive_words())
        body_layout.addWidget(self._section_clean_keywords())
        body_layout.addWidget(self._section_results())

        body_layout.addStretch()
        scroll.setWidget(body)

        outer = QVBoxLayout(central)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.addWidget(scroll)

        # ---- 状态栏 ----
        self.statusBar = QStatusBar()
        self.setStatusBar(self.statusBar)
        self.statusBar.setFont(Style.FONT_BODY)
        self.statusBar.showMessage("就绪")

    # -- 标题栏 ---------------------------------------------------------
    def _title_bar(self) -> QLabel:
        t = QLabel("  亚马迹多语言Listing生成器  v6.0")
        t.setFont(Style.FONT_TITLE)
        t.setStyleSheet(
            f"color: {Style.COLOR_PRIMARY}; "
            f"background: {Style.COLOR_BG}; "
            f"border-radius: 8px; "
            f"padding: 12px 16px; "
            f"font-size: 16pt; "
        )
        t.setAlignment(Qt.AlignCenter)
        return t

    # -- AI 接口设置（三列水平） ----------------------------------------
    def _section_ai_interface(self) -> QGroupBox:
        g = section("AI 接口设置")
        layout = QHBoxLayout()
        layout.setSpacing(12)
        layout.setContentsMargins(16, 14, 16, 14)

        self.edit_api_key = line("请输入 API Key")
        self.edit_endpoint = line("请输入 Endpoint URL")
        self.edit_model = line("请输入模型名称")

        layout.addWidget(label("API Key:"))
        layout.addWidget(self.edit_api_key)
        layout.addWidget(label("Endpoint URL:"))
        layout.addWidget(self.edit_endpoint)
        layout.addWidget(label("Model:"))
        layout.addWidget(self.edit_model)

        g.setLayout(layout)
        return g

    # -- 控制栏（统一左对齐） -------------------------------------------
    def _section_control_bar(self) -> QGroupBox:
        g = section("控制栏")
        layout = QVBoxLayout()
        layout.setSpacing(8)
        layout.setContentsMargins(16, 14, 16, 14)

        # 第一行：类目编码 + 按钮
        row1 = QHBoxLayout()
        row1.addWidget(label("类目编码:"))
        self.edit_category_code = line("请输入类目编码")
        self.edit_category_code.setMinimumWidth(160)
        row1.addWidget(self.edit_category_code)

        self.btn_load_data = btn("加载数据", Style.COLOR_SUCCESS)
        self.btn_save_data = btn("保存数据", Style.COLOR_WARNING)
        self.btn_new = btn("新建", Style.COLOR_DANGER)
        row1.addWidget(self.btn_load_data)
        row1.addWidget(self.btn_save_data)
        row1.addWidget(self.btn_new)
        row1.addStretch()
        layout.addLayout(row1)

        # 分隔线
        layout.addWidget(h_separator())

        # 第二行：目标语言
        row2 = QHBoxLayout()
        row2.addWidget(label("目标语言:"))
        self.combo_language = combo(["法语", "德语", "英语", "西语", "意语", "荷兰语"])
        row2.addWidget(self.combo_language)
        row2.addStretch()
        layout.addLayout(row2)

        g.setLayout(layout)
        return g

    # -- 商品信息（统一左对齐） ------------------------------------------
    def _section_product_info(self) -> QGroupBox:
        g = section("商品信息")
        layout = QVBoxLayout()
        layout.setSpacing(8)
        layout.setContentsMargins(16, 14, 16, 14)

        self.edit_dev_title = text_area(2)
        self.edit_dev_desc = text_area(2)
        self.edit_color = line()
        self.edit_size = line()
        self.edit_category = line()
        self.edit_features = text_area(3)

        layout.addWidget(label("开发标题/描述:"))
        layout.addWidget(self.edit_dev_title)

        layout.addWidget(label("详细描述:"))
        layout.addWidget(self.edit_dev_desc)

        # 颜色/图案、尺码/版型、类目 — 横向并排，每个标签在对应输入框左上角
        row_fields = QHBoxLayout()
        row_fields.setSpacing(10)

        col_color = QVBoxLayout()
        col_color.addWidget(label("颜色/图案"))
        col_color.addWidget(self.edit_color)

        col_size = QVBoxLayout()
        col_size.addWidget(label("尺码/版型"))
        col_size.addWidget(self.edit_size)

        col_cat = QVBoxLayout()
        col_cat.addWidget(label("类目"))
        col_cat.addWidget(self.edit_category)

        row_fields.addLayout(col_color, 1)
        row_fields.addLayout(col_size, 1)
        row_fields.addLayout(col_cat, 1)
        layout.addLayout(row_fields)

        layout.addWidget(label("综合特征描述:"))
        layout.addWidget(self.edit_features)

        layout.addWidget(label("AI识别图片:"))
        row_img = QHBoxLayout()
        self.btn_select_image = btn(" 选择图片 ", Style.COLOR_PRIMARY)
        self.label_image_info = label("", sub=True)
        row_img.addWidget(self.btn_select_image)
        row_img.addWidget(self.label_image_info)
        row_img.addStretch()
        layout.addLayout(row_img)

        g.setLayout(layout)
        return g

    # -- 关键词数据（四列） -----------------------------------------------
    def _section_keyword_data(self) -> QGroupBox:
        g = section("关键词数据")
        layout = QVBoxLayout()
        layout.setSpacing(8)
        layout.setContentsMargins(16, 14, 16, 14)

        hint = label("四列并排，用户自行填入关键词数据", sub=True)
        layout.addWidget(hint)

        grid = QHBoxLayout()
        grid.setSpacing(10)

        col_titles = ["流量词列表", "商品标题", "反复关键词", "反复到的前30asin标题"]
        self.text_keywords = []
        for title in col_titles:
            col = QVBoxLayout()
            col.addWidget(label(title))
            te = text_area(4)
            self.text_keywords.append(te)
            col.addWidget(te)
            grid.addLayout(col, 1)

        layout.addLayout(grid)
        g.setLayout(layout)
        return g

    # -- 敏感词排除 -----------------------------------------------------
    def _section_sensitive_words(self) -> QGroupBox:
        g = section("敏感词排除")
        layout = QVBoxLayout()
        layout.setSpacing(8)
        layout.setContentsMargins(16, 14, 16, 14)

        hint = label("预填品牌词 / 促销词，可编辑", sub=True)
        layout.addWidget(hint)
        self.edit_sensitive = text_area(3)
        layout.addWidget(self.edit_sensitive)
        g.setLayout(layout)
        return g

    # -- 清洗关键词（操作按钮区） ----------------------------------------
    def _section_clean_keywords(self) -> QGroupBox:
        g = section("清洗关键词")
        layout = QHBoxLayout()
        layout.setSpacing(12)
        layout.setContentsMargins(16, 14, 16, 14)

        self.btn_gen_search = btn("生成搜索词", Style.COLOR_PRIMARY, bold=True)
        self.btn_gen_search.setMinimumWidth(160)

        self.btn_gen_title_bullet = btn("一键生成标题 & 五点", Style.COLOR_SUCCESS, bold=True)
        self.btn_gen_title_bullet.setMinimumWidth(180)

        layout.addWidget(self.btn_gen_search)
        layout.addWidget(self.btn_gen_title_bullet)
        layout.addStretch()
        g.setLayout(layout)
        return g

    # -- 生成结果（统一左对齐） ------------------------------------------
    def _section_results(self) -> QGroupBox:
        g = section("生成结果")
        layout = QVBoxLayout()
        layout.setSpacing(8)
        layout.setContentsMargins(16, 14, 16, 14)

        layout.addWidget(label("搜索词 (≤250字符):"))
        row_search = QHBoxLayout()
        self.edit_search_words = line()
        self.edit_search_words.setReadOnly(True)
        self.edit_search_words.setStyleSheet(
            self.edit_search_words.styleSheet().replace("#CDD5E0", "#B0B8C4") +
            "QLineEdit { background: #F0F3F7; }"
        )
        self.btn_copy_search = btn("复制", Style.COLOR_PRIMARY)
        row_search.addWidget(self.edit_search_words)
        row_search.addWidget(self.btn_copy_search)
        layout.addLayout(row_search)

        layout.addWidget(label("标题:"))
        row_title = QHBoxLayout()
        self.edit_title = text_area(2)
        self.edit_title.setReadOnly(True)
        self.edit_title.setStyleSheet(
            self.edit_title.styleSheet().replace("#CDD5E0", "#B0B8C4") +
            "QTextEdit { background: #F0F3F7; }"
        )
        self.btn_copy_title = btn("复制", Style.COLOR_PRIMARY)
        row_title.addWidget(self.edit_title)
        row_title.addWidget(self.btn_copy_title)
        layout.addLayout(row_title)

        layout.addWidget(label("五点描述:"))
        row_bullet = QHBoxLayout()
        self.edit_bullets = text_area(6)
        self.edit_bullets.setReadOnly(True)
        self.edit_bullets.setStyleSheet(
            self.edit_bullets.styleSheet().replace("#CDD5E0", "#B0B8C4") +
            "QTextEdit { background: #F0F3F7; }"
        )
        self.btn_copy_bullets = btn("复制", Style.COLOR_PRIMARY)
        row_bullet.addWidget(self.edit_bullets)
        row_bullet.addWidget(self.btn_copy_bullets)
        layout.addLayout(row_bullet)

        layout.addWidget(label("长描述"))
        row_long_desc = QHBoxLayout()
        self.edit_long_description = text_area(10)
        self.edit_long_description.setReadOnly(True)
        self.edit_long_description.setStyleSheet(
            self.edit_long_description.styleSheet().replace("#CDD5E0", "#B0B8C4") +
            "QTextEdit { background: #F0F3F7; }"
        )
        self.btn_copy_long_desc = btn("复制", Style.COLOR_PRIMARY)
        row_long_desc.addWidget(self.edit_long_description)
        row_long_desc.addWidget(self.btn_copy_long_desc)
        layout.addLayout(row_long_desc)

        layout.addSpacing(4)
        self.label_long_desc_count = label("长描述: 0 字符")
        self.label_long_desc_count.setFont(QFont("Microsoft YaHei", 9, QFont.Bold))
        self.label_long_desc_count.setStyleSheet(f"color: {Style.COLOR_SUB};")
        layout.addWidget(self.label_long_desc_count)

        layout.addSpacing(4)
        self.label_title_count = label("标题: 0  |  五点: 0")
        self.label_title_count.setFont(QFont("Microsoft YaHei", 9, QFont.Bold))
        self.label_title_count.setStyleSheet(f"color: {Style.COLOR_SUB};")
        layout.addWidget(self.label_title_count)

        g.setLayout(layout)
        return g


if __name__ == "__main__":
    from PyQt5.QtWidgets import QApplication
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    w = MainWindow()
    w.show()
    sys.exit(app.exec_())
