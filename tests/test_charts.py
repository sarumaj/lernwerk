"""The chart types of G lines (scripts/build_content.py, render_graphic): each draws, malformed
specs are refused, and the scales put values where they belong.

Run with `python3 -m unittest discover -s tests` from the repository root.
"""
import pathlib, re, sys, unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent/'scripts'))
import build_content  # noqa: E402

render = build_content.render_graphic


def rects(svg, fill):
    """(y, height) of the rects with this fill, in drawing order (bars first, the legend swatch last)."""
    return [(float(y), float(h)) for y, h in re.findall(rf'<rect x="[^"]+" y="([^"]+)" width="[^"]+" height="([^"]+)" fill="{fill}" stroke="#222"/>', svg)]


class Types(unittest.TestCase):
    def test_every_type_renders(self):
        specs = [
            dict(t='table', h=['a', 'b'], r=[[1, 2.5]]),
            dict(t='line', x=[1, 2, 3], s={'a': [1, None, 3]}),
            dict(t='bar', x=['A', 'B'], s={'a': [1, 2], 'b': [2, 1]}),
            dict(t='stackedbar', x=['A', 'B'], s={'a': [1, 2], 'b': [2, 1]}),
            dict(t='log', x=[0, 1, 2], s={'a': [1, 10, 1000]}),
            dict(t='scatter', s={'a': [[1, 2], [3, 4]]}, ref=[[0, 0, 4, 4, 'y = x']]),
            dict(t='phase', c={'Grenze': [[0, 0], [10, 5]]}, r=[[2, 4, 'fest']], pt=[[5, 2.5, 'T']]),
            dict(t='multi', p=[dict(t='bar', ti='A', x=['x'], s={'a': [1]}), dict(t='table', cap='B', h=['h'], r=[[1]])]),
        ]
        self.assertEqual([s['t'] for s in specs], list(build_content.GRAPHICS))
        for spec in specs:
            with self.subTest(spec['t']):
                out = render(spec)
                self.assertTrue(out.startswith(('<svg', '<table', '<div class="multi">')), out[:40])

    def test_malformed_specs_are_refused(self):
        bad = [
            dict(t='line', x=[1, 2], s={'a': [1]}),
            dict(t='stackedbar', x=['A'], s={'a': [-1]}),
            dict(t='log', x=[1, 2], s={'a': [0, 10]}),
            dict(t='scatter', s={'a': [[1, 2, 3]]}),
            dict(t='multi', p=[dict(t='bar', x=['x'], s={'a': [1]})] * 2),
            dict(t='multi', p=[dict(t='bar', ti='A', x=['x'], s={'a': [1]})]),
        ]
        for spec in bad:
            with self.subTest(spec), self.assertRaises((ValueError, KeyError)): render(spec)


class Scales(unittest.TestCase):
    def test_stacked_segments_sit_on_each_other(self):
        svg = render(dict(t='stackedbar', x=['A'], s={'unten': [30], 'oben': [10]}, y=[0, 40]))
        (y_low, h_low), (y_top, h_top) = rects(svg, build_content.STACK_FILLS[0])[0], rects(svg, build_content.STACK_FILLS[1])[0]
        self.assertAlmostEqual(y_top + h_top, y_low, places=0)
        self.assertAlmostEqual(h_low / h_top, 3, places=1)

    def test_relative_stacks_fill_the_axis_to_100(self):
        svg = render(dict(t='stackedbar', rel=True, x=['A', 'B'], s={'a': [1, 30], 'b': [3, 10]}))
        tops = [y for y, _ in rects(svg, build_content.STACK_FILLS[1])[:2]]
        self.assertAlmostEqual(tops[0], tops[1], places=1)
        self.assertIn('>100<', svg)

    def test_log_axis_spaces_decades_evenly(self):
        self.assertEqual(build_content.log_ticks(2, 900)[0], [1, 10, 100, 1000])
        svg = render(dict(t='log', x=[0, 1, 2], s={'a': [1, 10, 100]}))
        ys = [float(y) for y in re.findall(r'<circle cx="[^"]+" cy="([^"]+)"', svg)]
        self.assertAlmostEqual(ys[0] - ys[1], ys[1] - ys[2], places=1)
        self.assertEqual(build_content.log_label(1e-6), '10<tspan dy="-6" font-size="9">−6</tspan>')
        self.assertEqual(build_content.log_label(0.01), '0,01')

    def test_large_numbers_group_their_thousands(self):
        self.assertEqual(build_content.log_label(100000), '100\u202f000')
        self.assertEqual(build_content.fmt(2020), '2020')
        self.assertEqual(build_content.fmt(-12500), '−12\u202f500')
        self.assertEqual(build_content.fmt(10000.5), '10000,5')

    def test_a_grid_step_can_be_given(self):
        svg = render(dict(t='stackedbar', rel=True, x=['A'], s={'a': [1], 'b': [3]}, ys=10))
        self.assertEqual(len(re.findall(r'stroke="#d4d4d8"/><text', svg)), 11)
        self.assertEqual(build_content.fixed_ticks(0, 4200, 500)[-1], 4500)
        with self.assertRaises(ValueError): render(dict(t='bar', x=['A'], s={'a': [100]}, ys=1))

    def test_long_tick_labels_widen_the_left_margin(self):
        x1 = lambda svg: float(re.search(r'<line x1="([^"]+)" x2="[^"]+" y1="[^"]+" y2="[^"]+" stroke="#d4d4d8"', svg).group(1))
        self.assertEqual(x1(render(dict(t='line', x=[1, 2], s={'a': [1, 50]}))), 62)
        self.assertGreaterEqual(x1(render(dict(t='log', x=[1, 2], s={'a': [10, 100000]}))), 30 + 6.8 * 7)

    def test_a_long_legend_wraps(self):
        places = build_content.legend_rows(['eine lange Bezeichnung'] * 4, 62, 544)
        self.assertGreater(places[-1][1], 0)
        self.assertTrue(all(x + 44 + 7.2 * 22 - 12 <= 544 for x, _ in places))


if __name__ == '__main__':
    unittest.main()
