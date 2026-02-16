# Automated UV-Vis Spectroscopy Analysis 

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg?logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

This repository contains a robust Python utility designed to automate the processing and visualization of Ultraviolet-Visible (UV-Vis) spectroscopy data. 

Unlike static plotting scripts, this tool is dynamic: it automatically detects the number of samples in a raw CSV file, identifies the peak absorbance wavelength ($\lambda_{max}$) for each curve, and generates a scalable, publication-ready figure compliant with physics journal standards.

## Key Features
* **Automated Peak Detection:** Algorithms mathematically identify the local maximum for every sample curve and annotate the legend with the precise $\lambda_{max}$ (e.g., "Solution A ($\lambda_{max}: 521 \text{ nm}$").
* **Dynamic Scalability:** The script is not hardcoded for a fixed number of lines. It adapts to any dataset size ($N$ samples), automatically generating a distinct color gradient (e.g., sequential Reds or Blues) to maintain visual clarity.
* **Robust Data Parsing:** Includes logic to handle regional CSV format discrepancies (semicolon vs. comma delimiters), ensuring reproducibility across different operating systems and instrument exports.
* **Publication Formatting:** Enforces strict DPI, font families (Arial/Helvetica), and line weights to ensure figures are legible in print.

## Dependencies
* `pandas` (Data manipulation)
* `matplotlib` (Visualization)
* `numpy` (Numerical operations)

## Usage
1. Place your raw UV-Vis data (`.csv`) in the `/data` directory.
2. Run the analysis script:
   ```bash
   python plot_uv_vis_auto.py
3. The processed TIFF figure will be generated in the /output directory, complete with a dynamically generated legend.

## Visual Output
The tool produces high-resolution (1200 DPI) TIFF images where:
- Curves are colored via a perceptual gradient map.
- Legends are automatically populated with sample names and calculated peak positions.
- Axes are scaled and labeled according to academic standards.

## Author
**Felipe Longaray Kadel**
*Materials Engineering Undergraduate - UFRGS*
* felipe.longaray@ufrgs.br



