from PIL import Image

from pdi_lab.__main__ import (
    mean_3x3,
    weighted_3x3,
    mean_5x5
)


def create_test_image():
    image = Image.new("L", (7, 7))

    values = [
        [0, 0, 0, 0, 0, 0, 0],
        [0, 50, 50, 50, 50, 50, 0],
        [0, 50, 100, 100, 100, 50, 0],
        [0, 50, 100, 200, 100, 50, 0],
        [0, 50, 100, 100, 100, 50, 0],
        [0, 50, 50, 50, 50, 50, 0],
        [0, 0, 0, 0, 0, 0, 0]
    ]

    for y in range(7):
        for x in range(7):
            image.putpixel((x, y), values[y][x])

    return image


def test_mean_3x3(tmp_path):
    image = create_test_image()

    input_path = tmp_path / "input.png"
    output_path = tmp_path / "mean_3x3.png"

    image.save(input_path)

    mean_3x3(
        str(input_path),
        str(output_path),
        "replicate"
    )

    result = Image.open(output_path)

    assert result.getpixel((3, 3)) == 111


def test_weighted_3x3(tmp_path):
    image = create_test_image()

    input_path = tmp_path / "input.png"
    output_path = tmp_path / "weighted_3x3.png"

    image.save(input_path)

    weighted_3x3(
        str(input_path),
        str(output_path),
        "replicate"
    )

    result = Image.open(output_path)

    assert result.getpixel((3, 3)) == 125


def test_mean_5x5(tmp_path):
    image = create_test_image()

    input_path = tmp_path / "input.png"
    output_path = tmp_path / "mean_5x5.png"

    image.save(input_path)

    mean_5x5(
        str(input_path),
        str(output_path),
        "replicate"
    )

    result = Image.open(output_path)

    assert result.getpixel((3, 3)) == 72