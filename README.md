# Pro Edit 2026: Streamlit Image Studio

A browser-based image editor built with Streamlit, Pillow, and EasyOCR. Upload an image or take a snapshot, apply basic edits, extract English text, and export the result.

## Features

- **Image input:** Upload JPG, JPEG, PNG, WEBP, BMP, or GIF files, or use Streamlit's camera capture widget.
- **Geometry:** Resize from 10% to 200%, rotate from -180° to 180°, and flip horizontally or vertically.
- **Adjustments:** Grayscale, contrast, brightness, and color inversion.
- **Text recognition:** Run English OCR with EasyOCR and download recognized text as `scanned_text.txt`.
- **Export:** Download edited images as PNG, JPEG, or WEBP.
- **Workspace reset:** Clear the current input and controls.
- **Local gallery:** Optionally save exported images to a configured folder on the machine running Streamlit.

## Requirements

- Python 3.9 or newer is a reasonable starting point; check compatibility with your installed package versions.
- Packages: `streamlit`, `Pillow`, `numpy`, `easyocr`.
- A camera and browser permission if using the camera input.
- Internet access may be needed when EasyOCR downloads its model files for the first time.

## Installation

1. Save `ImageEditorStreamlit.py` in your project directory.
2. Optionally create and activate a virtual environment:

   **Windows (PowerShell):**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **macOS / Linux:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   python -m pip install streamlit Pillow numpy easyocr
   ```

## Run

```bash
streamlit run ImageEditorStreamlit.py
```

Open the local URL displayed by Streamlit in your browser.

## Usage

1. Choose **Local File** or **Logitech C270** in the sidebar. The camera option uses Streamlit's camera widget and is not limited to that camera model.
2. Upload or capture an image.
3. Adjust scale, rotation, flips, colors, contrast, or brightness in the sidebar. The edited preview updates with the controls.
4. To extract text, select **Run OCR Scan**. If text is detected, review it and use **Save .txt**.
5. Choose **PNG**, **JPEG**, or **WEBP** under Export Settings, then click **Download** or **Save to Local Gallery**.
6. Use **Clear Workspace** to start over.

## Configuration

### Local gallery path

The script currently hardcodes a Windows-specific save directory:

```python
save_path = r"C:/Users/amitm/OneDrive/Documents/Reyansh/Python Scripts/images"
```

**Change this path** to a directory that exists or can be created on the computer hosting the Streamlit app. This is a server-side save operation, not a browser download. For a portable option, consider:

```python
save_path = os.path.join(os.path.dirname(__file__), "images")
```

### OCR language

The OCR reader is initialized with English:

```python
return easyocr.Reader(['en'])
```

Change the language configuration if your use case requires other supported languages.

## Notes and limitations

- The EasyOCR reader loads when the app starts, even if OCR is never used. Initial startup may therefore take longer.
- OCR results depend on image quality and text clarity.
- GIF uploads are processed as still images; animated frames are not preserved in the export workflow.
- Exporting a transparent image as JPEG removes transparency because JPEG does not support an alpha channel.
- The app applies edits in this order: resize, rotate, flip, contrast/brightness, grayscale, then invert.
- Local gallery filenames are generated from the number of files in the destination folder; this may overwrite an existing file if numbering collides.
- The camera label is descriptive only; the code does not explicitly connect to or configure a Logitech C270.

## Project structure

```text
project/
├── ImageEditorStreamlit.py
└── README.md
```

## Tech stack

- [Streamlit](https://streamlit.io/) for the user interface
- [Pillow](https://python-pillow.org/) for image transformations
- [NumPy](https://numpy.org/) for converting images into OCR-compatible arrays
- [EasyOCR](https://github.com/JaidedAI/EasyOCR) for text recognition

## Troubleshooting

- **Camera unavailable:** Check browser camera permissions and whether a camera is connected.
- **OCR model download fails:** Check connectivity and access to EasyOCR's model files.
- **Cannot save to gallery:** Update `save_path` and verify that the app process can write to the destination.
- **Dependency installation fails:** Check your Python version and platform compatibility, particularly for EasyOCR and its dependencies.

## License

No license was specified in the supplied source file. Add a `LICENSE` file if you intend to distribute this project under an explicit license.
