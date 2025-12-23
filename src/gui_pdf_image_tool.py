#PDF to Images (or Reverse)
#This program will take any PDF or image file and convert it to the opposite.
#Accepted file types are: PDF, JPG, JPEG & PNG


#Convertions:
#   PDF to PNG
#   PDF to JPG
#   PDF to JPEG
#   PNG to PDF
#   JPG to PDF
#   JPEG to PDF


#Libraries:
#Tkinter: Window GUI
#PyMuPDF (fitz) - performs the render of PDF pages into images (PNG or JPG)
#img2pdf - used to pack images into PDF files.

import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path

import fitz
import img2pdf


#Definition function - turns PDF into Images
#It converts each pages of a PDF into and image and saves it into out_dir

def pdf_to_images(pdf_path: Path, out_dir: Path, fmt: str, dpi: int, jpg_quality: int) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)

    #Opens the PDF document and use DPI to divide by 72 (points per inch in PDF internally)
    doc = fitz.open(str(pdf_path))
    zoom = dpi / 72.0
    mat = fitz.Matrix(zoom, zoom)

    #Loop thought each page in the PDF
    for i, page in enumerate(doc, start=1):

        #Render te page to a Pixmap (image buffer)
        pix = page.get_pixmap(matrix=mat, alpha=False)

        #Build the output file path
        out_file = out_dir / f"{pdf_path.stem}_p{i:03d}.{fmt}"

        #Save as PNG or JPG
        if fmt == "png":
            pix.save(str(out_file))
        else:
            pix.save(str(out_file), jpg_quality=jpg_quality)
    #Close the document
    doc.close()

#Definition - turns images to PDF
#It converts images into and PDF and saves it into out_pdf

def images_to_pdf(image_paths: list[Path], out_pdf: Path) -> None:
    out_pdf.parent.mkdir(parents=True, exist_ok=True)

    #Open  file in binary write mode and write the PDF bytes into it
    with open(out_pdf, "wb") as f:
        #Pass the list of file paths
        f.write(img2pdf.convert([str(p) for p in image_paths]))

#Application GUI
class App(tk.Tk):
    def __init__(self) -> None:
        super().__init__()

        self.title("PDF to Image Converter (& Reverse)")
        self.geometry("480x310")
        self.resizable(False, False)

        self.fmt_var = tk.StringVar(value="png")
        self.dpi_var = tk.IntVar(value=200)
        self.quality_var = tk.IntVar(value=85)

        #PDF to Image(s)
        tk.Label(self, text="PDF to Image(s)", font=("Segoe UI", 11, "bold")).pack(pady=(10, 6))

        #Row #1 - Format selection dropdown
        row1 = tk.Frame(self)
        row1.pack(pady=2)
        tk.Label(row1, text="Format:").pack(side=tk.LEFT)
        tk.OptionMenu(row1, self.fmt_var, "png", "jpg").pack(side=tk.LEFT, padx=8)

        #Row #2 - DPI and JPG quality entries
        row2 = tk.Frame(self)
        row2.pack(pady=2)

        tk.Label(row2, text="DPI:").pack(side=tk.LEFT)
        tk.Entry(row2, textvariable=self.dpi_var, width=6).pack(side=tk.LEFT, padx=8)
        tk.Label(row2, text="JPG Quality:").pack(side=tk.LEFT)
        tk.Entry(row2, textvariable=self.quality_var, width=6).pack(side=tk.LEFT, padx=8)

        #Button that triggers the PDF to image(s) conversion
        tk.Button(self, text="Select PDF and export image(s)", command=self.run_pdf2img).pack(pady=10)

        #Image(s) to PDF
        tk.Label(self, text="Images to PDF", font=("Segoe UI", 11, "bold")).pack(pady=(6, 6))

        #Button that triggers the image(s) to PDF conversion
        tk.Button(self, text="Select images and build PDF", command=self.run_img2pdf).pack(pady=6)

        #Status - show progress messages)
        self.status = tk.Label(self, text="Ready", anchor="w")
        self.status.pack(fill="x", padx=10, pady=(12, 0))

    #Status text update
    def set_status(self, msg: str) -> None:
        self.status.config(text=msg)
        self.update_idletasks()


    #Button action - PDF to Image(s) Conversion
    def run_pdf2img(self) -> None:

        #Ask user to pick an PDF file and output folder
        #Validates DPI and JPG quality
        #Converts PDF pages to images

        #Dialog to pick PDF file
        pdf_file = filedialog.askopenfilename(
            title="Select PDF",
            filetypes=[("PDF files", "*.pdf")],
        )
        if not pdf_file:
            return

        #Folder dialog to pick where images will be saved
        out_dir = filedialog.askdirectory(title="Select output folder")
        if not out_dir:
            return

        try:
            #Read the values in GUI controls
            fmt = self.fmt_var.get()
            dpi = int(self.dpi_var.get())
            q = int(self.quality_var.get())


            #Sample validation to avoid extreme values
            if dpi < 50 or dpi > 600:
                raise ValueError("DPI number must be between 50-600")
            if q < 1 or q > 100:
                raise ValueError("Quality number must be between 1-100")

            #Update status
            self.set_status("Converting PDF to images...")

            #Performs conversion
            pdf_to_images(Path(pdf_file), Path(out_dir), fmt, dpi, q)

            #Update status to done
            self.set_status("Done.")
            messagebox.showinfo("Success", "Image(s) exported.")

        #Exception if anything fails
        except Exception as e:
            self.set_status("Error.")
            messagebox.showerror("Error", str(e))
    #Image(s) to PDF file
    def run_img2pdf(self) -> None:

        #Ask user to pick image(s) and output folder
        #Build PDF pages from images - (selection order applies)
        img_files = filedialog.askopenfilenames(
            title="Select Images (order matters)",
            filetypes=[("Images", "*.png *.jpg *.jpeg")],
        )
        if not img_files:
            return

        #Dialog where to save the PDF file
        out_pdf = filedialog.asksaveasfilename(
            title="Save PDF as",
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf")],
        )
        if not out_pdf:
            return

        try:
            #Convert selected filenames into Path objects
            images = [Path(p) for p in img_files]
            self.set_status("Building PDF from images...")

            #Convert image(s) into PDF
            images_to_pdf(images, Path(out_pdf))
            self.set_status("Done.")
            messagebox.showinfo("Success", "PDF created")

        except Exception as e:
            self.set_status("Error.")
            messagebox.showerror("Error", str(e))

#Program entry point
if __name__ == "__main__":
    App().mainloop()
