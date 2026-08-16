from PIL import Image
from pdi_lab.__main__ import quant_16, quant_8, quant_4, quant_2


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


def test_quant_16(tmp_path):
    input_path = tmp_path / "input.png"
    output_path = tmp_path / "quant_16.png"

    create_test_image(input_path)

    quant_16(input_path, output_path)

    result = get_pixels(output_path)

    expected = [0, 68, 136, 187, 255]

    assert result == expected


def test_quant_8(tmp_path):
    input_path = tmp_path / "input.png"
    output_path = tmp_path / "quant_8.png"

    create_test_image(input_path)

    quant_8(input_path, output_path)

    result = get_pixels(output_path)

    expected = [0, 73, 146, 182, 255]

    assert result == expected


def test_quant_4(tmp_path):
    input_path = tmp_path / "input.png"
    output_path = tmp_path / "quant_4.png"

    create_test_image(input_path)

    quant_4(input_path, output_path)

    result = get_pixels(output_path)

    expected = [0, 85, 170, 170, 255]

    assert result == expected


def test_quant_2(tmp_path):
    input_path = tmp_path / "input.png"
    output_path = tmp_path / "quant_2.png"

    create_test_image(input_path)

    quant_2(input_path, output_path)

    result = get_pixels(output_path)

    expected = [0, 0, 255, 255, 255]

    assert result == expected