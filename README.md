## Requisitos

- Python 3.14.6
- Pillow
- pytest

## Instalações

Instalação da biblioteca Pillow:

```powershell
python -m pip install Pillow
```

Instalação do pytest para execução dos testes:

```powershell
python -m pip install pytest
```

## Execução

Os comandos abaixo devem ser executados a partir da pasta `src` usando:

```powershell
python -m pdi_lab
```

### M1.1 — Representação, canais e níveis de cinza

#### 1. Inspeção da imagem

```powershell
python -m pdi_lab --input ..\images\input\teste.png --operation inspect
```

#### 2. Cópia manual

```powershell
python -m pdi_lab --input ..\images\input\teste.png --output ..\images\output\copy.png --operation copy
```

#### 3. Separação do canal vermelho

```powershell
python -m pdi_lab --input ..\images\input\teste.png --output ..\images\output\channel_r.png --operation channel_r
```

#### 4. Separação do canal verde

```powershell
python -m pdi_lab --input ..\images\input\teste.png --output ..\images\output\channel_g.png --operation channel_g
```

#### 5. Separação do canal azul

```powershell
python -m pdi_lab --input ..\images\input\teste.png --output ..\images\output\channel_b.png --operation channel_b
```

#### 6. Conversão para tons de cinza — média simples

```powershell
python -m pdi_lab --input ..\images\input\teste.png --output ..\images\output\gray_average.png --operation gray_average
```

#### 7. Conversão para tons de cinza — média ponderada

```powershell
python -m pdi_lab --input ..\images\input\teste.png --output ..\images\output\gray_weighted.png --operation gray_weighted
```

#### 8. Quantização — 16 níveis

```powershell
python -m pdi_lab --input ..\images\output\gray_weighted.png --output ..\images\output\quant_16.png --operation quant_16
```

#### 9. Quantização — 8 níveis

```powershell
python -m pdi_lab --input ..\images\output\gray_weighted.png --output ..\images\output\quant_8.png --operation quant_8
```

#### 10. Quantização — 4 níveis

```powershell
python -m pdi_lab --input ..\images\output\gray_weighted.png --output ..\images\output\quant_4.png --operation quant_4
```

#### 11. Quantização — 2 níveis

```powershell
python -m pdi_lab --input ..\images\output\gray_weighted.png --output ..\images\output\quant_2.png --operation quant_2
```

### M1.2 — Transformações de intensidade

#### 1. Conversão para tons de cinza

```powershell
python -m pdi_lab --input ..\images\input\m1_2_a_dominio_valor.png --output ..\images\output\m1_2_gray_weighted.png --operation gray_weighted
```

#### 2. Brilho negativo — b = -50

```powershell
python -m pdi_lab --input ..\images\output\m1_2_gray_weighted.png --output ..\images\output\brightness_minus.png --operation brightness --b -50
```

#### 3. Brilho positivo — b = 50

```powershell
python -m pdi_lab --input ..\images\output\m1_2_gray_weighted.png --output ..\images\output\brightness_plus.png --operation brightness --b 50
```

#### 4. Contraste reduzido — α = 0,5

```powershell
python -m pdi_lab --input ..\images\output\m1_2_gray_weighted.png --output ..\images\output\contrast_05.png --operation contrast --alpha 0.5
```

#### 5. Contraste original — α = 1,0

```powershell
python -m pdi_lab --input ..\images\output\m1_2_gray_weighted.png --output ..\images\output\contrast_10.png --operation contrast --alpha 1.0
```

#### 6. Contraste aumentado — α = 1,5

```powershell
python -m pdi_lab --input ..\images\output\m1_2_gray_weighted.png --output ..\images\output\contrast_15.png --operation contrast --alpha 1.5
```

#### 7. Negativo

```powershell
python -m pdi_lab --input ..\images\output\m1_2_gray_weighted.png --output ..\images\output\negative.png --operation negative
```

#### 8. Limiarização — T = 100

```powershell
python -m pdi_lab --input ..\images\output\m1_2_gray_weighted.png --output ..\images\output\threshold_100.png --operation threshold --threshold 100
```

#### 9. Limiarização — T = 180

```powershell
python -m pdi_lab --input ..\images\output\m1_2_gray_weighted.png --output ..\images\output\threshold_180.png --operation threshold --threshold 180
```

#### 10. Histogramas 

python -m pdi_lab --input ..\images\output\m1_2_gray_weighted.png --output ..\images\output\histogram_original.csv --operation histogram


#### 11. Histograma Brilho Negativo 

python -m pdi_lab --input ..\images\output\brightness_minus.png --output ..\images\output\histogram_brightness_minus.csv --operation histogram

#### 12. Histograma Contraste Aumentado 

python -m pdi_lab --input ..\images\output\contrast_15.png --output ..\images\output\histogram_contrast_15.csv --operation histogram




## Execução dos testes

A partir da pasta raiz do projeto:

```powershell
$env:PYTHONPATH="src"
python -m pytest tests
```