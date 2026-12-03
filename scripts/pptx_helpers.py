"""Small helpers for editable PowerPoint elements built with python-pptx."""
import math

from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Inches, Pt

SLIDE_WIDTH = 13.333
SLIDE_HEIGHT = 7.5
MIN_MARGIN = 0.5
FONT_NAME = "Arial"


def _validate_font(font, *sizes):
    if font.casefold() not in {"arial", "calibri", "helvetica"}:
        raise ValueError("font must be Arial, Calibri, or Helvetica")
    if any(size < 12 for size in sizes):
        raise ValueError("text must be at least 12 pt")


def _validate_bounds(x, y, width, height):
    """Enforce the shared minimum outer margin for every added element."""
    if not all(math.isfinite(value) for value in (x, y, width, height)):
        raise ValueError("element coordinates and dimensions must be finite numbers")
    if width <= 0 or height <= 0:
        raise ValueError("width and height must be positive")
    if x < MIN_MARGIN or y < MIN_MARGIN:
        raise ValueError(f"elements must start at least {MIN_MARGIN} inches from the slide edge")
    if x + width > SLIDE_WIDTH - MIN_MARGIN or y + height > SLIDE_HEIGHT - MIN_MARGIN:
        raise ValueError(f"elements must stay within the {MIN_MARGIN}-inch outer margin")


def rgb(hex_color):
    """Convert a #RRGGBB string to python-pptx RGBColor."""
    if not isinstance(hex_color, str):
        raise TypeError("Color must be a six-digit hexadecimal string")
    value = hex_color.strip().lstrip("#")
    if len(value) != 6 or any(character not in "0123456789abcdefABCDEF" for character in value):
        raise ValueError("Color must contain exactly six hexadecimal digits")
    return RGBColor.from_string(value.upper())


def add_text(slide, text, x, y, width, height, *, size=14, color="17212B",
             bold=False, align=PP_ALIGN.LEFT, font=FONT_NAME, margin=0.04):
    _validate_bounds(x, y, width, height)
    _validate_font(font, size)
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(width), Inches(height))
    frame = box.text_frame
    frame.clear()
    frame.word_wrap = True
    frame.margin_left = frame.margin_right = Inches(margin)
    frame.margin_top = frame.margin_bottom = Inches(margin)
    paragraph = frame.paragraphs[0]
    paragraph.alignment = align
    run = paragraph.add_run()
    run.text = str(text)
    run.font.name = font
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = rgb(color)
    return box


def add_card(slide, x, y, width, height, title, body="", *, fill="F2F5F7",
             border="D7DEE5", accent="1769AA", title_size=16, body_size=13):
    _validate_bounds(x, y, width, height)
    _validate_font(FONT_NAME, title_size, body_size)
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y),
                                   Inches(width), Inches(height))
    shape.fill.solid()
    shape.fill.fore_color.rgb = rgb(fill)
    shape.line.color.rgb = rgb(border)
    shape.line.width = Pt(1)
    tf = shape.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.22)
    tf.margin_top = tf.margin_bottom = Inches(0.16)
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = title
    r.font.name, r.font.size, r.font.bold = FONT_NAME, Pt(title_size), True
    r.font.color.rgb = rgb(accent)
    if body:
        p2 = tf.add_paragraph()
        p2.space_before = Pt(7)
        r2 = p2.add_run()
        r2.text = body
        r2.font.name, r2.font.size = FONT_NAME, Pt(body_size)
        r2.font.color.rgb = rgb("17212B")
    return shape


def add_chevron(slide, x, y, width, height, *, fill="1769AA", text=None,
                text_color="FFFFFF", size=13):
    _validate_bounds(x, y, width, height)
    if text:
        _validate_font(FONT_NAME, size)
    shape = slide.shapes.add_shape(MSO_SHAPE.CHEVRON, Inches(x), Inches(y),
                                   Inches(width), Inches(height))
    shape.fill.solid()
    shape.fill.fore_color.rgb = rgb(fill)
    shape.line.fill.background()
    if text:
        tf = shape.text_frame
        tf.clear()
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
        run = tf.paragraphs[0].add_run()
        run.text = text
        run.font.name, run.font.size = FONT_NAME, Pt(size)
        run.font.color.rgb = rgb(text_color)
    return shape


def add_badge(slide, x, y, width, height, text, *, fill="E8F1F8",
              color="1769AA", size=12):
    _validate_bounds(x, y, width, height)
    _validate_font(FONT_NAME, size)
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y),
                                   Inches(width), Inches(height))
    shape.fill.solid()
    shape.fill.fore_color.rgb = rgb(fill)
    shape.line.fill.background()
    tf = shape.text_frame
    tf.clear()
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.08)
    tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    run = p.add_run()
    run.text = text
    run.font.name, run.font.size, run.font.bold = FONT_NAME, Pt(size), True
    run.font.color.rgb = rgb(color)
    return shape


def add_table(slide, x, y, width, height, rows, *, header_fill="1769AA",
              header_color="FFFFFF", body_fill="FFFFFF", border="D7DEE5", font_size=12):
    """Add a native PowerPoint table from a non-empty rectangular row sequence."""
    _validate_bounds(x, y, width, height)
    _validate_font(FONT_NAME, font_size)
    if not rows or not rows[0]:
        raise ValueError("rows must contain at least one non-empty row")
    columns = len(rows[0])
    if any(len(row) != columns for row in rows):
        raise ValueError("all table rows must have the same number of columns")
    table = slide.shapes.add_table(len(rows), columns, Inches(x), Inches(y),
                                   Inches(width), Inches(height)).table
    for row_idx, row in enumerate(rows):
        for col_idx, value in enumerate(row):
            cell = table.cell(row_idx, col_idx)
            cell.text = str(value)
            cell.fill.solid()
            cell.fill.fore_color.rgb = rgb(header_fill if row_idx == 0 else body_fill)
            cell.margin_left = cell.margin_right = Inches(0.08)
            cell.margin_top = cell.margin_bottom = Inches(0.04)
            for paragraph in cell.text_frame.paragraphs:
                for run in paragraph.runs:
                    run.font.name = FONT_NAME
                    run.font.size = Pt(font_size)
                    run.font.bold = row_idx == 0
                    run.font.color.rgb = rgb(header_color if row_idx == 0 else "17212B")
            _set_cell_border(cell, border)
    return table


def _set_cell_border(cell, color):
    """Apply a thin, explicit border to all four sides of a table cell."""
    color_value = str(rgb(color))
    properties = cell._tc.get_or_add_tcPr()
    for edge in ("lnL", "lnR", "lnT", "lnB"):
        line = OxmlElement(f"a:{edge}")
        line.set("w", str(Pt(0.75)))
        fill = OxmlElement("a:solidFill")
        stroke = OxmlElement("a:srgbClr")
        stroke.set("val", color_value)
        fill.append(stroke)
        line.append(fill)
        dash = OxmlElement("a:prstDash")
        dash.set("val", "solid")
        line.append(dash)
        properties.append(line)


def add_native_bar_chart(slide, x, y, width, height, categories, series, *,
                         title=None, colors=("1769AA", "0D7A75"), show_legend=False):
    """Add an editable clustered bar chart. series is {name: [values, ...]}."""
    _validate_bounds(x, y, width, height)
    if not categories or not series or not colors:
        raise ValueError("categories, series, and colors must be non-empty")
    if any(len(values) != len(categories) for values in series.values()):
        raise ValueError("each series must have one value per category")
    data = CategoryChartData()
    data.categories = categories
    for name, values in series.items():
        data.add_series(name, values)
    chart = slide.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(x), Inches(y),
                                   Inches(width), Inches(height), data).chart
    chart.has_title = bool(title)
    if title:
        chart.chart_title.text_frame.text = title
        for paragraph in chart.chart_title.text_frame.paragraphs:
            for run in paragraph.runs:
                run.font.name, run.font.size = FONT_NAME, Pt(14)
    chart.has_legend = show_legend and len(series) > 1
    if chart.has_legend:
        chart.legend.position = XL_LEGEND_POSITION.BOTTOM
    chart.value_axis.has_major_gridlines = True
    chart.category_axis.reverse_order = True
    for axis in (chart.category_axis, chart.value_axis):
        axis.tick_labels.font.name = FONT_NAME
        axis.tick_labels.font.size = Pt(12)
    for idx, chart_series in enumerate(chart.series):
        chart_series.format.fill.solid()
        chart_series.format.fill.fore_color.rgb = rgb(colors[idx % len(colors)])
    return chart


def new_presentation():
    """Create an empty 16:9 presentation."""
    prs = Presentation()
    prs.slide_width = Inches(SLIDE_WIDTH)
    prs.slide_height = Inches(SLIDE_HEIGHT)
    return prs
