"""
Automated UV-Vis Spectroscopy Analysis
======================================
Author: Felipe Longaray
Description: Automatically detects peaks (lambda_max) and generates 
             publication-quality plots from dynamic CSV datasets.
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import numpy as np
from pathlib import Path
from typing import Union

# ==========================================
# CONFIGURATION
# ==========================================
DATA_PATH = r"filepath" #Place your file path here
OUTPUT_FILENAME = "Figure_UVVis.tiff"

DPI = 1200
FIG_SIZE = (6, 5)
X_LIMITS = (400, 800)
Y_LIMITS = (0, 1.6)
COLOR_MAP = "Reds" 

class UVVisAnalyzer:
    """
    An automated pipeline for UV-Vis data: handles loading, cleaning, 
    peak detection, and dynamic plotting.
    """

    def __init__(self, filepath: Union[str, Path]):
        self.filepath = Path(filepath)
        self.data = None
        self._configure_plot_style()

    def _configure_plot_style(self):
        """Sets matplotlib parameters for academic journals."""
        plt.rcParams.update({
            'font.family': 'sans-serif',
            'font.sans-serif': ['Arial', 'Helvetica', 'DejaVu Sans'],
            'font.size': 11,
            'axes.labelsize': 11,
            'xtick.labelsize': 10,
            'ytick.labelsize': 10,
            'legend.fontsize': 10,
            'figure.autolayout': True
        })

    def load_data(self):
        """Loads CSV data with robust separator detection."""
        if not self.filepath.exists():
            raise FileNotFoundError(f"Data file not found at: {self.filepath}")

        try:
            # Attempt 1: Semicolon separator (Common in Brazil/EU)
            self.data = pd.read_csv(self.filepath, sep=';', decimal=',')
            
            # Fallback: Comma separator (Standard)
            if self.data.shape[1] < 2:
                print("   [INFO] Fallback: Detected comma separator.")
                self.data = pd.read_csv(self.filepath, sep=',', decimal='.')
            
            # Force numeric and drop empty rows
            self.data = self.data.apply(pd.to_numeric, errors='coerce').dropna()
            
            # Rename first column to 'Wavelength' for clarity
            self.data.rename(columns={self.data.columns[0]: 'Wavelength'}, inplace=True)
            print(f"   [SUCCESS] Loaded {len(self.data)} rows, {len(self.data.columns)-1} samples.")

        except Exception as e:
            print(f"   [CRITICAL] File load error: {e}")
            raise

    def get_peak_wavelength(self, column_name: str) -> float:
        """Finds the wavelength (lambda_max) corresponding to maximum absorbance."""
        max_idx = self.data[column_name].idxmax()
        return self.data.loc[max_idx, 'Wavelength']

    def generate_plot(self, output_dir: Union[str, Path]):
        """Iterates through columns, detects peaks, and plots curves."""
        if self.data is None:
            raise ValueError("Data not loaded. Call load_data() first.")

        fig, ax = plt.subplots(figsize=FIG_SIZE)
        
        wavelengths = self.data['Wavelength']
        sample_cols = self.data.columns[1:]
        num_samples = len(sample_cols)

        # Generate colors dynamically
        colors = cm.get_cmap(COLOR_MAP)(np.linspace(0.4, 0.9, num_samples))
        
        for i, col_name in enumerate(sample_cols):
            absorbance = self.data[col_name]
            peak_nm = self.get_peak_wavelength(col_name)
            
            # Dynamic Label with Lambda Max
            label_text = f"{col_name} ($\lambda_{{max}}$: {peak_nm:.0f} nm)"
            
            ax.plot(wavelengths, absorbance, 
                    label=label_text, 
                    color=colors[i], 
                    linewidth=2,
                    alpha=0.9)

        # Formatting
        ax.set_xlabel("Wavelength (nm)")
        ax.set_ylabel("Absorbance")
        ax.set_xlim(X_LIMITS)
        ax.set_ylim(Y_LIMITS)
        ax.legend(loc='upper right', frameon=False)

        # Save Logic
        save_path = Path(output_dir) / OUTPUT_FILENAME
        plt.savefig(save_path, dpi=DPI, pil_kwargs={"compression": "tiff_lzw"})
        print(f"   [SAVED] Figure generated at: {save_path}")
        plt.show()

if __name__ == "__main__":
    print("--- Starting Automated UV-Vis Analysis ---")
    
    analyzer = UVVisAnalyzer(DATA_PATH)
    
    analyzer.load_data()
    
    output_directory = Path(DATA_PATH).parent
    analyzer.generate_plot(output_directory)
    
    print("--- Complete ---")
