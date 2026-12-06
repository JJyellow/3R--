from PIL import Image
import pandas as pd


def image_to_csv(image_path, csv_path):
    img = Image.open(image_path).convert("RGB")

    width, height = img.size

    data = []

    for row in range(height):
        for col in range(width):
            r, g, b = img.getpixel((col, row))

            data.append({
                "row": row,
                "col": col,
                "r": r,
                "g": g,
                "b": b
            })

    # 寫入 CSV
    df = pd.DataFrame(data)
    df.to_csv(csv_path, index=False)

    print(f"Image size: {width}x{height}")
    print(f"Saved to: {csv_path}")


image_to_csv(
    r"123.jpg",
    "x808.csv"
)