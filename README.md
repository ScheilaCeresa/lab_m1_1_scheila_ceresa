## Requisitos
    - Python 3.14.6
    - Pillow
    - pytest

## Instalações

Instalação da biblioteca Pillow:

    "python -m pip install Pillow"

Instalação do pytest para execução dos testes:

    "python -m pip install pytest"


## Deve ser executado a partir da pasta src, "python -m pdi_lab......"

1. Inspeção da imagem

python -m pdi_lab --input ..\images\input\teste.png --operation inspect

2. Cópia manual

python -m pdi_lab --input ..\images\input\teste.png --output ..\images\output\copy.png --operation copy

3. Separação do canal vermelho

python -m pdi_lab --input ..\images\input\teste.png --output ..\images\output\channel_r.png --operation channel_r

4. Separação do canal verde

python -m pdi_lab --input ..\images\input\teste.png --output ..\images\output\channel_g.png --operation channel_g

5. Separação do canal azul

python -m pdi_lab --input ..\images\input\teste.png --output ..\images\output\channel_b.png --operation channel_b

6. Conversão para tons de cinza — média simples

python -m pdi_lab --input ..\images\input\teste.png --output ..\images\output\gray_average.png --operation gray_average

7. Conversão para tons de cinza — média ponderada

python -m pdi_lab --input ..\images\input\teste.png --output ..\images\output\gray_weighted.png --operation gray_weighted

8. Quantização — 16 níveis

python -m pdi_lab --input ..\images\output\gray_weighted.png --output ..\images\output\quant_16.png --operation quant_16

9. Quantização — 8 níveis

python -m pdi_lab --input ..\images\output\gray_weighted.png --output ..\images\output\quant_8.png --operation quant_8

10. Quantização — 4 níveis

python -m pdi_lab --input ..\images\output\gray_weighted.png --output ..\images\output\quant_4.png --operation quant_4

11. Quantização — 2 níveis

python -m pdi_lab --input ..\images\output\gray_weighted.png --output ..\images\output\quant_2.png --operation quant_2


## Execução dos testes

$env:PYTHONPATH="src"

    "python -m pytest tests"