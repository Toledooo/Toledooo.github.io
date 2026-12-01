import re

from generator.art import pipeline_svg


def test_pipeline_has_filled_node_per_node():
    svg = pipeline_svg(["A", "B", "C"], "A → B → C")
    assert svg.count('class="pipe-fill"') == 3
    assert svg.count("<clipPath") == 3  # o brilho é recortado no formato de cada nó
    assert svg.count('class="pipe-link"') == 2


def test_two_slashes_per_node_with_identical_geometry_for_sync():
    svg = pipeline_svg(["A", "B", "C"], "x")
    wide = re.findall(r'class="shine wide" points="([^"]+)"', svg)
    thin = re.findall(r'class="shine thin" points="([^"]+)"', svg)
    assert len(wide) == len(thin) == 3
    # Mesmos pontos em todos os nós: é o que faz o brilho passar sincronizado entre os cards.
    assert len(set(wide)) == 1 and len(set(thin)) == 1


def test_slashes_start_left_of_diagram_and_travel_past_its_end():
    svg = pipeline_svg(["A", "B"], "x")
    width = float(re.search(r'viewBox="0 0 ([\d.]+)', svg).group(1))
    xs = [float(p.split(",")[0]) for p in re.search(r'class="shine thin" points="([^"]+)"', svg).group(1).split()]
    dist = float(re.search(r"--dist:([\d.]+)px", svg).group(1))
    assert max(xs) < 0 and min(xs) + dist > width


def test_hover_origin_is_fixed_per_node():
    svg = pipeline_svg(["A", "B"], "x")
    assert len(re.findall(r"--cx:[\d.]+px;--cy:[\d.]+px", svg)) == 2


def test_pipeline_escapes_labels():
    svg = pipeline_svg(["<b>x</b>"], "l")
    assert "<b>x</b>" not in svg and "&lt;b&gt;" in svg


def test_pipeline_empty():
    assert pipeline_svg([], "x") == ""
