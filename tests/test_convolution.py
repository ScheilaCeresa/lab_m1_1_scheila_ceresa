from PIL import Image
from pdi_lab.__main__ import convolution


def test_kernel_identity(tmp_path):
    image = Image.new("L", (5, 5), 100)

    input_path = tmp_path / "input.png"
    output_path = tmp_path / "output.png"

    image.save(input_path)

    kernel = [
        [0, 0, 0],
        [0, 1, 0],
        [0, 0, 0]
    ]

    convolution(
        str(input_path),
        str(output_path),
        kernel,
        "ignore"
    )

    result = Image.open(output_path)

    for y in range(5):
        for x in range(5):
            assert result.getpixel((x, y)) == 100