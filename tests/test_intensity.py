from PIL import Image

from pdi_lab.__main__ import (
    brightness,
    contrast,
    negative,
    threshold
)


def create_test_image(path):
    image = Image.new("L", (5, 1))

    values = [0, 64, 128, 192, 255]

    for x in range(5):
        image.putpixel((x, 0), values[x])

    image.save(path)


def get_pixels(path):
    image = Image.open(path)

    values = []

    for x in range(image.width):
        values.append(image.getpixel((x, 0)))

    return values


def test_brightness_negative(tmp_path):
    input_path = tmp_path / "input.png"
    output_path = tmp_path / "brightness_minus.png"

    create_test_image(input_path)

    brightness(input_path, output_path, -50)

    result = get_pixels(output_path)

    expected = [0, 14, 78, 142, 205]

    assert result == expected


def test_brightness_positive(tmp_path):
    input_path = tmp_path / "input.png"
    output_path = tmp_path / "brightness_plus.png"

    create_test_image(input_path)

    brightness(input_path, output_path, 50)

    result = get_pixels(output_path)

    expected = [50, 114, 178, 242, 255]

    assert result == expected


def test_contrast_reduced(tmp_path):
    input_path = tmp_path / "input.png"
    output_path = tmp_path / "contrast_05.png"

    create_test_image(input_path)

    contrast(input_path, output_path, 0.5)

    result = get_pixels(output_path)

    expected = [64, 96, 128, 160, 192]

    assert result == expected


def test_contrast_identity(tmp_path):
    input_path = tmp_path / "input.png"
    output_path = tmp_path / "contrast_10.png"

    create_test_image(input_path)

    contrast(input_path, output_path, 1.0)

    result = get_pixels(output_path)

    expected = [0, 64, 128, 192, 255]

    assert result == expected


def test_contrast_increased(tmp_path):
    input_path = tmp_path / "input.png"
    output_path = tmp_path / "contrast_15.png"

    create_test_image(input_path)

    contrast(input_path, output_path, 1.5)

    result = get_pixels(output_path)

    expected = [0, 32, 128, 224, 255]

    assert result == expected


def test_negative(tmp_path):
    input_path = tmp_path / "input.png"
    output_path = tmp_path / "negative.png"

    create_test_image(input_path)

    negative(input_path, output_path)

    result = get_pixels(output_path)

    expected = [255, 191, 127, 63, 0]

    assert result == expected


def test_threshold_100(tmp_path):
    input_path = tmp_path / "input.png"
    output_path = tmp_path / "threshold_100.png"

    create_test_image(input_path)

    threshold(input_path, output_path, 100)

    result = get_pixels(output_path)

    expected = [0, 0, 255, 255, 255]

    assert result == expected


def test_threshold_180(tmp_path):
    input_path = tmp_path / "input.png"
    output_path = tmp_path / "threshold_180.png"

    create_test_image(input_path)

    threshold(input_path, output_path, 180)

    result = get_pixels(output_path)

    expected = [0, 0, 0, 255, 255]

    assert result == expected


def test_brightness_saturation(tmp_path):
    input_path = tmp_path / "input.png"
    output_path = tmp_path / "brightness_saturation.png"

    create_test_image(input_path)

    brightness(input_path, output_path, 100)

    result = get_pixels(output_path)

    expected = [100, 164, 228, 255, 255]

    assert result == expected