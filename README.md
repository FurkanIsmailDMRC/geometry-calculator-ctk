# Geometry Area & Perimeter Calculator 📐

A modern desktop geometry simulator built with Python and **CustomTkinter**, featuring a clean dark-mode UI and dynamic content switching for various geometric shapes.

## Features 🚀
- **Modern UI:** Built using CustomTkinter with a sleek dark theme (`#1a1a1a`).
- **Dynamic Content Area:** Seamlessly switch between different shape calculation pages without opening new windows.
- **Supported Shapes:**
  - **Square:** Calculate area and perimeter using side length.
  - **Rectangle:** Calculate area and perimeter using short and long sides.
  - **Triangle:** Uses **Heron's Formula** based on 3 sides (`a`, `b`, `c`) with built-in triangle inequality validation.
  - **Circle:** Calculate area and perimeter using radius (`r`) and `math.pi`.
- **Error Handling:** Graceful input validation to prevent crashes from invalid numbers or empty fields.

---

## Screenshots 📸

### Mein Menu
![Main Screen](screenshots/mainmenu.png)

### Triangle Calculation
![Triangle Screen](screenshots/triangle.png)

### Circle Calculation
![Circle Screen](screenshots/circle.png)

---

## Requirements 📦
Make sure you have Python installed, then install the required CustomTkinter library:

```bash
pip install customtkinter
