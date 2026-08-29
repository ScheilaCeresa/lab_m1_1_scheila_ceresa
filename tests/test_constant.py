from PIL import Image

from pdi_lab.__main__ import convolution


def test_imagem_constante(tmp_path):
    image = Image.new("L", (5, 5), 100)

    input_path = tmp_path / "input.png"
    output_path = tmp_path / "output.png"

    image.save(input_path)

    kernel = [
        [1/9, 1/9, 1/9],
        [1/9, 1/9, 1/9],
        [1/9, 1/9, 1/9]
    ]

    convolution(
        str(input_path),
        str(output_path),
        kernel,
        "replicate"
    )

    result = Image.open(output_path)

    for y in range(5):
        for x in range(5):
            assert result.getpixel((x, y)) == 100