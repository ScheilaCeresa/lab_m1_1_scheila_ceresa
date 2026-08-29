from PIL import Image

from pdi_lab.__main__ import convolution


def test_imagem_impulso(tmp_path):
    image = Image.new("L", (5, 5), 0)

    image.putpixel((2, 2), 255)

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
        "ignore"
    )

    result = Image.open(output_path)

    assert result.getpixel((2, 2)) == 28

    assert result.getpixel((1, 1)) == 28
    assert result.getpixel((1, 2)) == 28
    assert result.getpixel((1, 3)) == 28
    assert result.getpixel((2, 1)) == 28
    assert result.getpixel((2, 3)) == 28
    assert result.getpixel((3, 1)) == 28
    assert result.getpixel((3, 2)) == 28
    assert result.getpixel((3, 3)) == 28