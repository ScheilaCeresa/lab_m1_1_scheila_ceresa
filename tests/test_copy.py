from PIL import Image


def test_copy():
    original = Image.open("images/input/m1_1_a_rgb_quantizacao.png")
    copy = Image.open("images/output/copy.png")

    if original.size != copy.size:
        print("ERRO: dimensões diferentes")
        return

    if original.mode != copy.mode:
        print("ERRO: modos diferentes")
        return

    width, height = original.size

    for y in range(height):
        for x in range(width):
            original_pixel = original.getpixel((x, y))
            copy_pixel = copy.getpixel((x, y))

            if original_pixel != copy_pixel:
                print(f"ERRO: pixel diferente em ({x}, {y})")
                print(f"Original: {original_pixel}")
                print(f"Cópia: {copy_pixel}")
                return

    print("COPY OK: todos os pixels são idênticos")


if __name__ == "__main__":
    test_copy()