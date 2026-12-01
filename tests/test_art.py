from generator.art import pipeline_svg


def test_pipeline_has_filled_node_and_shine_per_node():
    svg = pipeline_svg(["A", "B", "C"], "A → B → C")
    assert svg.count('class="pipe-fill"') == 3
    assert svg.count('class="shine"') == 3
    assert svg.count("<clipPath") == 3  # o brilho é recortado no formato de cada nó
    assert svg.count('class="pipe-link"') == 2


def test_pipeline_escapes_labels():
    svg = pipeline_svg(["<b>x</b>"], "l")
    assert "<b>x</b>" not in svg and "&lt;b&gt;" in svg


def test_pipeline_empty():
    assert pipeline_svg([], "x") == ""
