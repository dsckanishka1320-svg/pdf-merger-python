# PDF Merger

A simple Python application that merges multiple PDF files into a single PDF document. The program validates input files, allows users to specify a custom output filename, and automatically saves the merged PDF in an `Output` folder.

## Features

- Merge multiple PDF files into one document.
- Automatically adds the `.pdf` extension if omitted.
- Checks whether input PDF files exist.
- Allows users to specify a custom output filename.
- Creates an `Output` folder automatically if it does not exist.
- Displays progress while merging PDFs.
- Beginner-friendly and easy-to-understand code.

## Project Structure

```
pdf_merger/
│
├── main.py
├── README.md
├── requirements.txt
├── LICENSE
├── .gitignore
│
├── sample_pdf/
│   ├── advanced.pdf
│   ├── segmentation.pdf
│   └── soft_skill.pdf
│
├── Output/
│   └── .gitkeep
│
└── screenshots/
    └── demo.png
```

## Requirements

- Python 3.x
- PyPDF2

## Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/pdf-merger.git
```

2. Navigate to the project directory:

```bash
cd pdf-merger
```

3. Install the required package:

```bash
pip install -r requirements.txt
```

## Usage

Run the program:

```bash
python main.py
```

Example:

```
Enter the number of PDFs to merge: 3

Enter PDF 1 filename: advanced
Enter PDF 2 filename: segmentation
Enter PDF 3 filename: soft_skill

Enter output filename: merged

Adding advanced.pdf...
Adding segmentation.pdf...
Adding soft_skill.pdf...

PDFs merged successfully!
Saved as: Output/merged.pdf
```



## Future Improvements

- Drag-and-drop support
- Graphical User Interface (GUI)
- Merge PDFs from different folders
- Password-protected PDF support
- Command-line arguments
- PDF splitting functionality

## License

This project is licensed under the MIT License.