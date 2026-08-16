import argparse
from PIL import Image


def validate_rgb(image):
    if image.mode != "RGB":
        raise ValueError(
            f"A operação exige uma imagem RGB. Tipo recebido: {image.mode}"
        )


def open_image(input_path):
    try:
        return Image.open(input_path)
    except FileNotFoundError:
        raise ValueError(f"Imagem não encontrada: {input_path}")
    except Exception as error:
        raise ValueError(f"Não foi possível abrir a imagem: {error}")


def inspect_image(input_path):
    image = open_image(input_path)

    width, height = image.size
    channels = len(image.getbands())
    image_type = image.mode
    total_pixels = width * height

    print(f"width={width}")
    print(f"height={height}")
    print(f"channels={channels}")
    print(f"type={image_type}")
    print(f"bands={image.getbands()}")
    print(f"pixels={total_pixels}")

    if channels == 1:
        minimum = 255
        maximum = 0
        total = 0

        for y in range(height):
            for x in range(width):
                pixel = image.getpixel((x, y))

                if pixel < minimum:
                    minimum = pixel

                if pixel > maximum:
                    maximum = pixel

                total += pixel

        average = total / total_pixels

        print(f"min={minimum}")
        print(f"max={maximum}")
        print(f"mean={average}")

    elif channels == 3:
        minimum = [255, 255, 255]
        maximum = [0, 0, 0]
        total = [0, 0, 0]

        for y in range(height):
            for x in range(width):
                pixel = image.getpixel((x, y))

                for channel in range(3):
                    value = pixel[channel]

                    if value < minimum[channel]:
                        minimum[channel] = value

                    if value > maximum[channel]:
                        maximum[channel] = value

                    total[channel] += value

        names = ["r", "g", "b"]

        for channel in range(3):
            average = total[channel] / total_pixels

            print(f"{names[channel]}_min={minimum[channel]}")
            print(f"{names[channel]}_max={maximum[channel]}")
            print(f"{names[channel]}_mean={average}")

    else:
        raise ValueError(
            f"Número de canais não suportado: {channels}"
        )


def copy_image(input_path, output_path):
    image = open_image(input_path)

    width, height = image.size
    new_image = Image.new(image.mode, image.size)

    for y in range(height):
        for x in range(width):
            pixel = image.getpixel((x, y))
            new_image.putpixel((x, y), pixel)

    new_image.save(output_path)


def channel_r(input_path, output_path):
    image = open_image(input_path)

    validate_rgb(image)

    width, height = image.size
    new_image = Image.new("RGB", image.size)

    for y in range(height):
        for x in range(width):
            pixel = image.getpixel((x, y))

            r = pixel[0]

            new_pixel = (r, 0, 0)

            new_image.putpixel((x, y), new_pixel)

    new_image.save(output_path)


def channel_g(input_path, output_path):
    image = open_image(input_path)

    validate_rgb(image)

    width, height = image.size
    new_image = Image.new("RGB", image.size)

    for y in range(height):
        for x in range(width):
            pixel = image.getpixel((x, y))

            g = pixel[1]

            new_pixel = (0, g, 0)

            new_image.putpixel((x, y), new_pixel)

    new_image.save(output_path)


def channel_b(input_path, output_path):
    image = open_image(input_path)

    validate_rgb(image)

    width, height = image.size
    new_image = Image.new("RGB", image.size)

    for y in range(height):
        for x in range(width):
            pixel = image.getpixel((x, y))

            b = pixel[2]

            new_pixel = (0, 0, b)

            new_image.putpixel((x, y), new_pixel)

    new_image.save(output_path)


def gray_average(input_path, output_path):
    image = open_image(input_path)

    validate_rgb(image)

    width, height = image.size
    new_image = Image.new("L", image.size)

    for y in range(height):
        for x in range(width):
            pixel = image.getpixel((x, y))

            r = pixel[0]
            g = pixel[1]
            b = pixel[2]

            gray = round((r + g + b) / 3)

            if gray < 0:
                gray = 0

            if gray > 255:
                gray = 255

            new_image.putpixel((x, y), gray)

    new_image.save(output_path)


def gray_weighted(input_path, output_path):
    image = open_image(input_path)

    validate_rgb(image)

    width, height = image.size
    new_image = Image.new("L", image.size)

    for y in range(height):
        for x in range(width):
            pixel = image.getpixel((x, y))

            r = pixel[0]
            g = pixel[1]
            b = pixel[2]

            gray = round(0.299 * r + 0.587 * g + 0.114 * b)

            if gray < 0:
                gray = 0

            if gray > 255:
                gray = 255

            new_image.putpixel((x, y), gray)

    new_image.save(output_path)


def quant_16(input_path, output_path):
    image = open_image(input_path)

    if image.mode != "L":
        raise ValueError(
            "A quantização exige uma imagem em níveis de cinza (L)."
        )

    width, height = image.size
    new_image = Image.new("L", image.size)

    for y in range(height):
        for x in range(width):
            pixel = image.getpixel((x, y))

            level = round(pixel / 255 * 15)
            quantized = round(level * 255 / 15)

            if quantized < 0:
                quantized = 0

            if quantized > 255:
                quantized = 255

            new_image.putpixel((x, y), quantized)

    new_image.save(output_path)


def quant_8(input_path, output_path):
    image = open_image(input_path)

    if image.mode != "L":
        raise ValueError(
            "A quantização exige uma imagem em níveis de cinza (L)."
        )

    width, height = image.size
    new_image = Image.new("L", image.size)

    for y in range(height):
        for x in range(width):
            pixel = image.getpixel((x, y))

            level = round(pixel / 255 * 7)
            quantized = round(level * 255 / 7)

            if quantized < 0:
                quantized = 0

            if quantized > 255:
                quantized = 255

            new_image.putpixel((x, y), quantized)

    new_image.save(output_path)


def quant_4(input_path, output_path):
    image = open_image(input_path)

    if image.mode != "L":
        raise ValueError(
            "A quantização exige uma imagem em níveis de cinza (L)."
        )

    width, height = image.size
    new_image = Image.new("L", image.size)

    for y in range(height):
        for x in range(width):
            pixel = image.getpixel((x, y))

            level = round(pixel / 255 * 3)
            quantized = round(level * 255 / 3)

            if quantized < 0:
                quantized = 0

            if quantized > 255:
                quantized = 255

            new_image.putpixel((x, y), quantized)

    new_image.save(output_path)


def quant_2(input_path, output_path):
    image = open_image(input_path)

    if image.mode != "L":
        raise ValueError(
            "A quantização exige uma imagem em níveis de cinza (L)."
        )

    width, height = image.size
    new_image = Image.new("L", image.size)

    for y in range(height):
        for x in range(width):
            pixel = image.getpixel((x, y))

            level = round(pixel / 255)
            quantized = round(level * 255)

            if quantized < 0:
                quantized = 0

            if quantized > 255:
                quantized = 255

            new_image.putpixel((x, y), quantized)

    new_image.save(output_path)


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--input", required=True)
    parser.add_argument("--output")
    parser.add_argument("--operation", required=True)

    args = parser.parse_args()

    if args.operation == "inspect":
        inspect_image(args.input)

    elif args.operation == "copy":
        copy_image(args.input, args.output)

    elif args.operation == "channel_r":
        channel_r(args.input, args.output)

    elif args.operation == "channel_g":
        channel_g(args.input, args.output)

    elif args.operation == "channel_b":
        channel_b(args.input, args.output)

    elif args.operation == "gray_average":
        gray_average(args.input, args.output)

    elif args.operation == "gray_weighted":
        gray_weighted(args.input, args.output)

    elif args.operation == "quant_16":
        quant_16(args.input, args.output)

    elif args.operation == "quant_8":
        quant_8(args.input, args.output)

    elif args.operation == "quant_4":
        quant_4(args.input, args.output)

    elif args.operation == "quant_2":
        quant_2(args.input, args.output)

    else:
        print(f"Operação não implementada: {args.operation}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())