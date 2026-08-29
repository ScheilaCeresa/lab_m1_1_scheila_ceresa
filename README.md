## Processamento de Imagens — 2026-02

### Laboratórios M1.1, M1.2 e M1.3

#### Requisitos

Python 3.14.6

Pillow

pytest

#### Instalações

Instalação da biblioteca Pillow:

python -m pip install Pillow

Instalação do pytest para execução dos testes:

python -m pip install pytest

#### Estrutura do projeto

lab_m1_1_scheila_ceresa/
├── images/
│   ├── input/
│   └── output/
├── src/
│   └── pdi_lab/
│       ├── __init__.py
│       └── __main__.py
├── tests/
│   ├── test_copy.py
│   ├── test_gray.py
│   ├── test_quantization.py
│   ├── test_intensity.py
│   ├── test_convolution.py
│   ├── test_constant.py
│   ├── test_impulse.py
│   ├── test_step_vertical.py
│   ├── test_step_horizontal.py
│   ├── test_filters.py
│   ├── test_laplacian.py
│   └── test_sobel.py
├── README.md
└── REPORT.md

#### Execução

Os comandos das operações devem ser executados a partir da pasta src.

Exemplo:

"python -m pdi_lab"

Antes de executar os testes, a partir da pasta raiz do projeto:

"$env:PYTHONPATH="src""

### M1.1 — Representação, canais e níveis de cinza

#### Execução das operações

1. Inspeção da imagem

python -m pdi_lab --input ..\images\input\m1_1_a_rgb_quantizacao.png --operation inspect

2. Cópia manual

python -m pdi_lab --input ..\images\input\m1_1_a_rgb_quantizacao.png --output ..\images\output\copy.png --operation copy

3. Separação do canal vermelho

python -m pdi_lab --input ..\images\input\m1_1_a_rgb_quantizacao.png --output ..\images\output\channel_r.png --operation channel_r

4. Separação do canal verde

python -m pdi_lab --input ..\images\input\m1_1_a_rgb_quantizacao.png --output ..\images\output\channel_g.png --operation channel_g

5. Separação do canal azul

python -m pdi_lab --input ..\images\input\m1_1_a_rgb_quantizacao.png --output ..\images\output\channel_b.png --operation channel_b

6. Conversão para tons de cinza — média simples

python -m pdi_lab --input ..\images\input\m1_1_a_rgb_quantizacao.png --output ..\images\output\gray_average.png --operation gray_average

7. Conversão para tons de cinza — média ponderada

python -m pdi_lab --input ..\images\input\m1_1_a_rgb_quantizacao.png --output ..\images\output\gray_weighted.png --operation gray_weighted

8. Quantização — 16 níveis

python -m pdi_lab --input ..\images\output\gray_weighted.png --output ..\images\output\quant_16.png --operation quant_16

9. Quantização — 8 níveis

python -m pdi_lab --input ..\images\output\gray_weighted.png --output ..\images\output\quant_8.png --operation quant_8

10. Quantização — 4 níveis

python -m pdi_lab --input ..\images\output\gray_weighted.png --output ..\images\output\quant_4.png --operation quant_4

11. Quantização — 2 níveis

python -m pdi_lab --input ..\images\output\gray_weighted.png --output ..\images\output\quant_2.png --operation quant_2

### M1.2 — Transformações de intensidade

#### Execução das operações

1. Conversão para tons de cinza

python -m pdi_lab --input ..\images\input\m1_2_a_dominio_valor.png --output ..\images\output\m1_2_gray_weighted.png --operation gray_weighted

2. Brilho negativo — b = -50

python -m pdi_lab --input ..\images\output\m1_2_gray_weighted.png --output ..\images\output\brightness_minus.png --operation brightness --b -50

3. Brilho positivo — b = 50

python -m pdi_lab --input ..\images\output\m1_2_gray_weighted.png --output ..\images\output\brightness_plus.png --operation brightness --b 50

4. Contraste reduzido — alpha = 0.5

python -m pdi_lab --input ..\images\output\m1_2_gray_weighted.png --output ..\images\output\contrast_05.png --operation contrast --alpha 0.5

5. Contraste original — alpha = 1.0

python -m pdi_lab --input ..\images\output\m1_2_gray_weighted.png --output ..\images\output\contrast_10.png --operation contrast --alpha 1.0

6. Contraste aumentado — alpha = 1.5

python -m pdi_lab --input ..\images\output\m1_2_gray_weighted.png --output ..\images\output\contrast_15.png --operation contrast --alpha 1.5

7. Negativo

python -m pdi_lab --input ..\images\output\m1_2_gray_weighted.png --output ..\images\output\negative.png --operation negative

8. Limiarização — T = 100

python -m pdi_lab --input ..\images\output\m1_2_gray_weighted.png --output ..\images\output\threshold_100.png --operation threshold --threshold 100

9. Limiarização — T = 180

python -m pdi_lab --input ..\images\output\m1_2_gray_weighted.png --output ..\images\output\threshold_180.png --operation threshold --threshold 180

10. Histograma da imagem original

python -m pdi_lab --input ..\images\output\m1_2_gray_weighted.png --output ..\images\output\histogram_original.csv --operation histogram

11. Histograma do brilho negativo

python -m pdi_lab --input ..\images\output\brightness_minus.png --output ..\images\output\histogram_brightness_minus.csv --operation histogram

12. Histograma do contraste aumentado

python -m pdi_lab --input ..\images\output\contrast_15.png --output ..\images\output\histogram_contrast_15.csv --operation histogram

### M1.3 — Convolução e filtragem espacial

#### Execução das operações

1. Convolução genérica — média 3x3 com borda ignorada

python -m pdi_lab --input ..\images\output\m1_2_gray_weighted.png --output ..\images\output\mean_3x3_ignore.png --operation mean_3x3

2. Convolução genérica — média 3x3 com borda replicada

python -m pdi_lab --input ..\images\output\m1_2_gray_weighted.png --output ..\images\output\mean_3x3_replicate.png --operation mean_3x3 --border replicate

3. Média ponderada 3x3

python -m pdi_lab --input ..\images\output\m1_3_a_espacial_bordas.png --output ..\images\output\weighted_3x3.png --operation weighted_3x3

4. Média 5x5

python -m pdi_lab --input ..\images\output\m1_3_a_espacial_bordas.png --output ..\images\output\mean_5x5.png --operation mean_5x5

5. Laplaciano

python -m pdi_lab --input ..\images\output\m1_3_a_espacial_bordas.png --output ..\images\output\laplacian.png --operation laplacian

6. Sobel

python -m pdi_lab --input ..\images\output\m1_3_a_espacial_bordas.png --output ..\images\output\sobel.png --operation sobel

#### Execução dos testes

Os testes devem ser executados a partir da pasta raiz do projeto.

Primeiro configure o PYTHONPATH:

"$env:PYTHONPATH="src""

#### M1.1 — Testes

Teste de cópia

python -m pytest tests\test_copy.py

Teste de tons de cinza

python -m pytest tests\test_gray.py

Teste de quantização

python -m pytest tests\test_quantization.py

#### M1.2 — Testes

Teste de transformações de intensidade

python -m pytest tests\test_intensity.py

#### M1.3 — Testes

Teste de convolução

python -m pytest tests\test_convolution.py

Teste de imagem constante

python -m pytest tests\test_constant.py

Teste de imagem impulso

python -m pytest tests\test_impulse.py

Teste de degrau vertical

python -m pytest tests\test_step_vertical.py

Teste de degrau horizontal

python -m pytest tests\test_step_horizontal.py

Teste dos filtros

python -m pytest tests\test_filters.py

Teste do Laplaciano

python -m pytest tests\test_laplacian.py

Teste do Sobel

python -m pytest tests\test_sobel.py

Rodar todos os testes

#### Para executar todos os testes dos laboratórios M1.1, M1.2 e M1.3:

python -m pytest tests

Verificação detalhada dos testes

Para executar todos os testes mostrando cada teste individualmente:

python -m pytest tests -v

Para executar os testes com informações resumidas:

python -m pytest tests -q

Testes esperados

Ao executar todos os testes, o resultado esperado é que todos sejam aprovados:

============================= test session starts =============================
collected XX items

tests\test_copy.py .
tests\test_gray.py .
tests\test_quantization.py ....
tests\test_intensity.py .........
tests\test_convolution.py .
tests\test_constant.py .
tests\test_impulse.py .
tests\test_step_vertical.py .
tests\test_step_horizontal.py .
tests\test_filters.py .
tests\test_laplacian.py .
tests\test_sobel.py .

============================== XX passed ==============================

#### Operações implementadas

M1.1

Inspeção da imagem;

cópia manual;

separação dos canais R, G e B;

conversão para tons de cinza por média simples;

conversão para tons de cinza por média ponderada;

quantização em 16, 8, 4 e 2 níveis.

M1.2

ajuste de brilho;

ajuste de contraste;

negativo;

limiarização binária;

histograma manual.

M1.3

convolução genérica;

tratamento de borda por ignorar/cópia;

tratamento de borda por replicação;

média 3x3;

média ponderada 3x3;

média 5x5;

Laplaciano;

realce;

Sobel Gx;

Sobel Gy;

magnitude aproximada;

magnitude euclidiana.

Arquivos de saída

As imagens e histogramas gerados pelas operações são armazenados em:

images/output/

Exemplos:

copy.png
channel_r.png
channel_g.png
channel_b.png
gray_average.png
gray_weighted.png
quant_16.png
quant_8.png
quant_4.png
quant_2.png

m1_2_gray_weighted.png
brightness_minus.png
brightness_plus.png
contrast_05.png
contrast_10.png
contrast_15.png
negative.png
threshold_100.png
threshold_180.png
histogram_original.csv
histogram_brightness_minus.csv
histogram_contrast_15.csv

mean_3x3_ignore.png
mean_3x3_replicate.png
weighted_3x3.png
mean_5x5.png
laplacian.png
sobel.png