from PIL import Image

from pdi_lab.__main__ import sobel


def test_sobel_degrau_vertical(tmp_path):
    image = Image.new("L", (5, 5))

    for y in range(5):
        for x in range(5):
            if x < 2:
                image.putpixel((x, y), 0)
            else:
                image.putpixel((x, y), 255)

    input_path = tmp_path / "input.png"
    output_path = tmp_path / "sobel.png"

    image.save(input_path)

    sobel(
        str(input_path),
        str(output_path),
        "replicate"
    )

    result = Image.open(output_path)

    assert result.getpixel((2, 2)) > 0


def test_sobel_degrau_horizontal(tmp_path):
    image = Image.new("L", (5, 5))

    for y in range(5):
        for x in range(5):
            if y < 2:
                image.putpixel((x, y), 0)
            else:
                image.putpixel((x, y), 255)

    input_path = tmp_path / "input.png"
    output_path = tmp_path / "sobel.png"

    image.save(input_path)

    sobel(
        str(input_path),
        str(output_path),
        "replicate"
    )

    result = Image.open(output_path)

    assert result.getpixel((2, 2)) > 0  