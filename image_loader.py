# import os
# from PIL import Image, ImageOps


# def load_pizza_image(name, path, size):
#     if not os.path.exists(path):
#         raise FileNotFoundError(
#             f"'{name}' üçün şəkil tapılmadı: {path}\n"
#             f"Zəhmət olmasa şəkli 'images' qovluğuna qoyun."
#         )
#     img = Image.open(path).convert("RGBA")
#     img = ImageOps.fit(img, size, Image.LANCZOS)
#     return img