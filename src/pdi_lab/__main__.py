import argparse
from PIL import Image
import math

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


## =========================================================================================

## Parte m1.2 

def validate_gray(image):
    if image.mode != "L":
        raise ValueError(
            f"A operação exige uma imagem em níveis de cinza (L). "
            f"Tipo recebido: {image.mode}"
        )


def limit_value(value):
    if value < 0:
        return 0
    if value > 255:
        return 255
    return round(value)


def brightness(input_path, output_path, b):
    image = open_image(input_path)

    validate_gray(image)

    width, height = image.size
    new_image = Image.new("L", image.size)

    for y in range(height):
        for x in range(width):
            pixel = image.getpixel((x, y))

            new_pixel = pixel + b
            new_pixel = limit_value(new_pixel)

            new_image.putpixel((x, y), new_pixel)

    new_image.save(output_path)


def contrast(input_path, output_path, alpha):
    image = open_image(input_path)

    validate_gray(image)

    width, height = image.size
    new_image = Image.new("L", image.size)

    for y in range(height):
        for x in range(width):
            pixel = image.getpixel((x, y))

            new_pixel = alpha * (pixel - 128) + 128
            new_pixel = limit_value(new_pixel)

            new_image.putpixel((x, y), new_pixel)

    new_image.save(output_path)


def negative(input_path, output_path):
    image = open_image(input_path)

    validate_gray(image)

    width, height = image.size
    new_image = Image.new("L", image.size)

    for y in range(height):
        for x in range(width):
            pixel = image.getpixel((x, y))

            new_pixel = 255 - pixel

            new_image.putpixel((x, y), new_pixel)

    new_image.save(output_path)


def threshold(input_path, output_path, threshold_value):
    image = open_image(input_path)

    validate_gray(image)

    if threshold_value < 0 or threshold_value > 255:
        raise ValueError(
            "O limiar deve estar entre 0 e 255."
        )

    width, height = image.size
    new_image = Image.new("L", image.size)

    for y in range(height):
        for x in range(width):
            pixel = image.getpixel((x, y))

            if pixel < threshold_value:
                new_pixel = 0
            else:
                new_pixel = 255

            new_image.putpixel((x, y), new_pixel)

    new_image.save(output_path)

def histogram(input_path, output_path):
    image = open_image(input_path)

    validate_gray(image)

    histogram = [0] * 256

    width, height = image.size

    for y in range(height):
        for x in range(width):
            pixel = image.getpixel((x, y))

            histogram[pixel] += 1

    with open(output_path, "w", encoding="utf-8") as file:
        file.write("intensidade,quantidade\n")

        for intensity in range(256):
            file.write(
                f"{intensity},{histogram[intensity]}\n"
            )


## =========================================================================================

## Parte m1.3

def get_pixel_replicate(image, x, y):
    width, height = image.size

    if x < 0:
        x = 0
    elif x >= width:
        x = width - 1

    if y < 0:
        y = 0
    elif y >= height:
        y = height - 1

    return image.getpixel((x, y))


def validate_kernel(kernel):
    if not kernel:
        raise ValueError("O kernel não pode estar vazio.")

    size = len(kernel)

    for row in kernel:
        if len(row) != size:
            raise ValueError("O kernel deve ser quadrado.")

    if size % 2 == 0:
        raise ValueError("O kernel deve possuir dimensão ímpar.")


def convolution(input_path, output_path, kernel, border="ignore"):
    image = open_image(input_path)

    validate_gray(image)
    validate_kernel(kernel)

    if border not in ["ignore", "replicate"]:
        raise ValueError(
            "Estratégia de borda inválida. Use 'ignore' ou 'replicate'."
        )

    width, height = image.size
    new_image = Image.new("L", image.size)

    kernel_size = len(kernel)
    offset = kernel_size // 2

    for y in range(height):
        for x in range(width):

            if border == "ignore":
                if (
                    x - offset < 0
                    or x + offset >= width
                    or y - offset < 0
                    or y + offset >= height
                ):
                    new_image.putpixel(
                        (x, y),
                        image.getpixel((x, y))
                    )
                    continue

            total = 0.0

            for ky in range(kernel_size):
                for kx in range(kernel_size):

                    pixel_x = x + kx - offset
                    pixel_y = y + ky - offset

                    if border == "replicate":
                        pixel = get_pixel_replicate(
                            image,
                            pixel_x,
                            pixel_y
                        )
                    else:
                        pixel = image.getpixel(
                            (pixel_x, pixel_y)
                        )

                    total += pixel * kernel[ky][kx]

            total = round(total)

            if total < 0:
                total = 0

            if total > 255:
                total = 255

            new_image.putpixel(
                (x, y),
                total
            )

    new_image.save(output_path)

def mean_3x3(input_path, output_path, border="ignore"):
    kernel = [
        [1/9, 1/9, 1/9],
        [1/9, 1/9, 1/9],
        [1/9, 1/9, 1/9]
    ]

    convolution(
        input_path,
        output_path,
        kernel,
        border
    )


def weighted_3x3(input_path, output_path, border="ignore"):
    kernel = [
        [1/16, 2/16, 1/16],
        [2/16, 4/16, 2/16],
        [1/16, 2/16, 1/16]
    ]

    convolution(
        input_path,
        output_path,
        kernel,
        border
    )


def mean_5x5(input_path, output_path, border="ignore"):
    kernel = [
        [1/25, 1/25, 1/25, 1/25, 1/25],
        [1/25, 1/25, 1/25, 1/25, 1/25],
        [1/25, 1/25, 1/25, 1/25, 1/25],
        [1/25, 1/25, 1/25, 1/25, 1/25],
        [1/25, 1/25, 1/25, 1/25, 1/25]
    ]

    convolution(
        input_path,
        output_path,
        kernel,
        border
    )

def laplacian(input_path, output_path, border="ignore"):
    image = open_image(input_path)

    validate_gray(image)

    kernel = [
        [0, 1, 0],
        [1, -4, 1],
        [0, 1, 0]
    ]

    width, height = image.size
    new_image = Image.new("L", image.size)

    for y in range(height):
        for x in range(width):

            total = 0
            valid = True

            for ky in range(3):
                for kx in range(3):

                    px = x + kx - 1
                    py = y + ky - 1

                    if border == "ignore":
                        if px < 0 or px >= width or py < 0 or py >= height:
                            valid = False
                            break

                    elif border == "replicate":
                        if px < 0:
                            px = 0
                        elif px >= width:
                            px = width - 1

                        if py < 0:
                            py = 0
                        elif py >= height:
                            py = height - 1

                    else:
                        raise ValueError(
                            "Estratégia de borda inválida."
                        )

                    pixel = image.getpixel((px, py))
                    total += pixel * kernel[ky][kx]

                if not valid:
                    break

            if not valid:
                new_pixel = image.getpixel((x, y))
            else:
                # O Laplaciano pode produzir valores negativos.
                # Para visualizar a intensidade da borda,
                # usamos o valor absoluto.
                new_pixel = abs(total)

                if new_pixel > 255:
                    new_pixel = 255

            new_image.putpixel((x, y), new_pixel)

    new_image.save(output_path)

def sharpen_laplacian(input_path, output_path, border="ignore"):
    image = open_image(input_path)

    validate_gray(image)

    kernel = [
        [0, 1, 0],
        [1, -4, 1],
        [0, 1, 0]
    ]

    width, height = image.size
    new_image = Image.new("L", image.size)

    for y in range(height):
        for x in range(width):
            total = 0

            for ky in range(3):
                for kx in range(3):

                    px = x + kx - 1
                    py = y + ky - 1

                    if border == "ignore":
                        if px < 0 or px >= width or py < 0 or py >= height:
                            total = None
                            break

                    elif border == "replicate":
                        if px < 0:
                            px = 0
                        elif px >= width:
                            px = width - 1

                        if py < 0:
                            py = 0
                        elif py >= height:
                            py = height - 1

                    else:
                        raise ValueError(
                            "Estratégia de borda inválida."
                        )

                    if total is not None:
                        pixel = image.getpixel((px, py))
                        total += pixel * kernel[ky][kx]

                if total is None:
                    break

            if total is None:
                new_pixel = image.getpixel((x, y))
            else:
                new_pixel = image.getpixel((x, y)) - total

                if new_pixel < 0:
                    new_pixel = 0

                if new_pixel > 255:
                    new_pixel = 255

            new_image.putpixel((x, y), new_pixel)

    new_image.save(output_path)

def sobel_gx(input_path, output_path, border="ignore"):
    kernel = [
        [-1, 0, 1],
        [-2, 0, 2],
        [-1, 0, 1]
    ]

    convolution(
        input_path,
        output_path,
        kernel,
        border
    )

def sobel_gy(input_path, output_path, border="ignore"):
    kernel = [
        [-1, -2, -1],
        [0, 0, 0],
        [1, 2, 1]
    ]

    convolution(
        input_path,
        output_path,
        kernel,
        border
    )

def sobel_magnitude(input_path, output_path, border="ignore"):
    image = open_image(input_path)

    validate_gray(image)

    gx_kernel = [
        [-1, 0, 1],
        [-2, 0, 2],
        [-1, 0, 1]
    ]

    gy_kernel = [
        [-1, -2, -1],
        [0, 0, 0],
        [1, 2, 1]
    ]

    width, height = image.size
    new_image = Image.new("L", image.size)

    for y in range(height):
        for x in range(width):

            gx = 0
            gy = 0
            valid = True

            for ky in range(3):
                for kx in range(3):

                    px = x + kx - 1
                    py = y + ky - 1

                    if border == "ignore":
                        if px < 0 or px >= width or py < 0 or py >= height:
                            valid = False
                            break

                    elif border == "replicate":
                        if px < 0:
                            px = 0
                        elif px >= width:
                            px = width - 1

                        if py < 0:
                            py = 0
                        elif py >= height:
                            py = height - 1

                    else:
                        raise ValueError(
                            "Estratégia de borda inválida."
                        )

                    pixel = image.getpixel((px, py))

                    gx += pixel * gx_kernel[ky][kx]
                    gy += pixel * gy_kernel[ky][kx]

                if not valid:
                    break

            if not valid:
                new_pixel = image.getpixel((x, y))
            else:
                magnitude = math.sqrt(gx ** 2 + gy ** 2)

                if magnitude > 255:
                    magnitude = 255

                new_pixel = round(magnitude)

            new_image.putpixel((x, y), new_pixel)

    new_image.save(output_path)

def sobel_magnitude_approx(input_path, output_path, border="ignore"):
    image = open_image(input_path)

    validate_gray(image)

    gx_kernel = [
        [-1, 0, 1],
        [-2, 0, 2],
        [-1, 0, 1]
    ]

    gy_kernel = [
        [-1, -2, -1],
        [0, 0, 0],
        [1, 2, 1]
    ]

    width, height = image.size
    new_image = Image.new("L", image.size)

    for y in range(height):
        for x in range(width):

            gx = 0
            gy = 0
            valid = True

            for ky in range(3):
                for kx in range(3):

                    px = x + kx - 1
                    py = y + ky - 1

                    if border == "ignore":
                        if px < 0 or px >= width or py < 0 or py >= height:
                            valid = False
                            break

                    elif border == "replicate":
                        if px < 0:
                            px = 0
                        elif px >= width:
                            px = width - 1

                        if py < 0:
                            py = 0
                        elif py >= height:
                            py = height - 1

                    else:
                        raise ValueError(
                            "Estratégia de borda inválida."
                        )

                    pixel = image.getpixel((px, py))

                    gx += pixel * gx_kernel[ky][kx]
                    gy += pixel * gy_kernel[ky][kx]

                if not valid:
                    break

            if not valid:
                new_pixel = image.getpixel((x, y))
            else:
                magnitude = abs(gx) + abs(gy)

                if magnitude > 255:
                    magnitude = 255

                new_pixel = round(magnitude)

            new_image.putpixel((x, y), new_pixel)

    new_image.save(output_path)

def sobel(input_path, output_path, border="ignore"):
    sobel_magnitude(
        input_path,
        output_path,
        border
    )


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--input", required=True)
    parser.add_argument("--output")
    parser.add_argument("--operation", required=True)
    parser.add_argument("--b", type=int)
    parser.add_argument("--alpha", type=float)
    parser.add_argument("--threshold", type=int)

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

    elif args.operation == "brightness":
        if args.b is None:
            parser.error("A operação brightness exige --b.")
        brightness(args.input, args.output, args.b)

    elif args.operation == "contrast":
        if args.alpha is None:
            parser.error("A operação contrast exige --alpha.")
        contrast(args.input, args.output, args.alpha)

    elif args.operation == "negative":
        negative(args.input, args.output)

    elif args.operation == "threshold":
        if args.threshold is None:
            parser.error("A operação threshold exige --threshold.")
        threshold(args.input, args.output, args.threshold)

    elif args.operation == "histogram":
        histogram(args.input, args.output)

    elif args.operation == "mean_3x3":
        mean_3x3(args.input, args.output)

    elif args.operation == "weighted_3x3":
        weighted_3x3(args.input, args.output)

    elif args.operation == "mean_5x5":
        mean_5x5(args.input, args.output)

    elif args.operation == "laplacian":
        laplacian(args.input, args.output)

    elif args.operation == "sharpen_laplacian":
        sharpen_laplacian(args.input, args.output)

    elif args.operation == "sobel_gx":
        sobel_gx(args.input, args.output)

    elif args.operation == "sobel_gy":
        sobel_gy(args.input, args.output)

    elif args.operation == "sobel_magnitude":
        sobel_magnitude(args.input, args.output)

    elif args.operation == "sobel_magnitude_approx":
        sobel_magnitude_approx(args.input, args.output)

    elif args.operation == "sobel":
        sobel(args.input, args.output)

    else:
        print(f"Operação não implementada: {args.operation}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())