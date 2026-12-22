# Manhattan from Landsat

New York City, USA · 2024 imagery · April 2026

Central Park stands out against the dense grid of Manhattan even when the city is reduced to four classes.

I grouped Landsat 8 imagery into water, open space or vegetation, and two levels of built intensity. Park boundaries help check what each class represents on the ground. A single pixel can mix buildings, trees and pavement, especially along the river or at the edge of a park.

[![Manhattan in four classes with Central Park and the reservoir visible](https://csinga.github.io/previews/manhattan.jpg)](https://csinga.github.io/media/manhattan.png)

[Portfolio study](https://csinga.github.io/projects/manhattan/) · [Plate 1](https://csinga.github.io/media/manhattan.png)

## Reproducible example

The map above comes from my portfolio. I wrote the Python example below with synthetic inputs to make the method inspectable. Its output describes the sample only.

The example classifies five pixels, skips a masked pixel and includes an ambiguity score for each prediction.

## Run the example

The example uses only the Python 3.11+ standard library. Run these commands from the repository root.

```sh
python spectra.py
python spectra.py example.json -o report.json
python -m unittest -v
```

[Sample input](example.json) · [Example output](result.json) · [Implementation](spectra.py) · [Tests](test_spectra.py)

## How it works

Each pixel holds four surface reflectance values in green, red, near-infrared and shortwave infrared order. Replace the four reference spectra with locally sampled class means. Euclidean distance supplies a nearest-centroid prediction. The difference between the first two distances measures separation.

## Interpretation and limits

The four reference centroids are teaching values. The margin is a diagnostic in reflectance space, not a probability. Mask clouds and shadows first, validate against independent samples and investigate low margins.

Author · Cedric Singa
