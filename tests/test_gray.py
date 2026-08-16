from PIL import Image


def test_gray():
    average = Image.open("images/output/gray_average.png")
    weighted = Image.open("images/output/gray_weighted.png")

    width, height = average.size
    different_pixels = 0

    for y in range(height):
        for x in range(width):
            pixel_average = average.getpixel((x, y))
            pixel_weighted = weighted.getpixel((x, y))

            if pixel_average != pixel_weighted:
                different_pixels += 1

    print(f"Pixels diferentes: {different_pixels}")


if __name__ == "__main__":
    test_gray()