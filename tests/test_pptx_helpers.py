import tempfile
import unittest
from pathlib import Path

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE
from pptx.oxml.ns import qn
from pptx.util import Inches

from scripts import pptx_helpers as helpers


class PptxHelperTests(unittest.TestCase):
    def setUp(self):
        self.presentation = helpers.new_presentation()
        self.slide = self.presentation.slides.add_slide(self.presentation.slide_layouts[6])

    def test_new_presentation_has_widescreen_dimensions_and_no_slides(self):
        presentation = helpers.new_presentation()

        self.assertEqual(presentation.slide_width, Inches(13.333))
        self.assertEqual(presentation.slide_height, Inches(7.5))
        self.assertEqual(len(presentation.slides), 0)

    def test_rgb_accepts_hash_and_normalizes_case(self):
        self.assertEqual(str(helpers.rgb("#ab12ef")), "AB12EF")

    def test_rgb_rejects_invalid_color_length(self):
        with self.assertRaises(ValueError):
            helpers.rgb("#12345")

    def test_rgb_rejects_non_string_input(self):
        with self.assertRaises(TypeError):
            helpers.rgb(None)

    def test_shape_helpers_create_native_editable_elements(self):
        helpers.add_text(self.slide, "Takeaway", 0.65, 0.6, 5, 0.5, size=24)
        helpers.add_card(self.slide, 0.65, 1.3, 3.5, 2, "Priority", "Outcome")
        helpers.add_chevron(self.slide, 4.4, 1.8, 1, 0.7, text="Next")
        helpers.add_badge(self.slide, 5.6, 1.8, 1.3, 0.4, "Verified")

        self.assertEqual(len(self.slide.shapes), 4)
        self.assertEqual(self.slide.shapes[0].shape_type, MSO_SHAPE_TYPE.TEXT_BOX)
        self.assertTrue(all(shape.shape_type != MSO_SHAPE_TYPE.PICTURE for shape in self.slide.shapes))

    def test_shape_helpers_reject_elements_outside_minimum_margin(self):
        with self.assertRaises(ValueError):
            helpers.add_text(self.slide, "Outside", 0.2, 0.6, 2, 0.5)

        with self.assertRaises(ValueError):
            helpers.add_card(self.slide, 11, 6, 2, 1, "Outside")

    def test_text_rejects_small_body_type_and_unsafe_fonts(self):
        with self.assertRaises(ValueError):
            helpers.add_text(self.slide, "Small", 0.65, 0.6, 3, 0.5, size=11)

        with self.assertRaises(ValueError):
            helpers.add_text(self.slide, "Unsupported", 0.65, 0.6, 3, 0.5, font="Comic Sans")

    def test_shape_helpers_reject_non_finite_coordinates(self):
        with self.assertRaises(ValueError):
            helpers.add_badge(self.slide, float("nan"), 0.6, 1, 0.4, "Invalid")

    def test_table_requires_rectangular_rows(self):
        with self.assertRaises(ValueError):
            helpers.add_table(self.slide, 0.65, 1, 5, 2, [["A", "B"], ["C"]])

    def test_table_applies_requested_cell_border_color(self):
        table = helpers.add_table(
            self.slide,
            0.65,
            1,
            5,
            1.5,
            [["A"], ["B"]],
            border="123456",
        )
        line = table.cell(0, 0)._tc.get_or_add_tcPr().find(qn("a:lnL"))

        self.assertIsNotNone(line)
        color = line.find(qn("a:solidFill")).find(qn("a:srgbClr"))
        self.assertEqual(color.get("val"), "123456")

    def test_table_and_chart_are_native_powerpoint_objects(self):
        table = helpers.add_table(
            self.slide,
            0.65,
            1,
            5,
            1.5,
            [["Phase", "Outcome"], ["Pilot", "Validated workflow"]],
        )
        chart = helpers.add_native_bar_chart(
            self.slide,
            6,
            1,
            6,
            3,
            ["Pilot", "Scale"],
            {"Value": [2, 5]},
        )

        self.assertEqual(len(table.rows), 2)
        self.assertEqual(len(chart.series), 1)
        self.assertEqual(len(self.slide.shapes), 2)
        self.assertEqual(chart.category_axis.tick_labels.font.size.pt, 12)

    def test_presentation_round_trip_preserves_native_table_and_chart(self):
        helpers.add_table(self.slide, 0.65, 1, 5, 1.5, [["A"], ["B"]])
        helpers.add_native_bar_chart(self.slide, 6, 1, 6, 3, ["A"], {"Value": [1]})

        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "smoke.pptx"
            self.presentation.save(path)
            reopened = Presentation(path)

        self.assertEqual(len(reopened.slides), 1)
        self.assertTrue(any(shape.has_table for shape in reopened.slides[0].shapes))
        self.assertTrue(any(shape.has_chart for shape in reopened.slides[0].shapes))


if __name__ == "__main__":
    unittest.main()
