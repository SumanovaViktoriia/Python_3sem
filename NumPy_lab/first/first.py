import os
import numpy as np
from PIL import Image


input_folder = 'lunar_images'
output_folder = 'lunar_images_enhanced'

if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Проходим по всем файлам в папке
for filename in os.listdir(input_folder):
    if filename.endswith(('.jpg')):
        file_path = os.path.join(input_folder, filename)

        img = Image.open(file_path)
        data = np.array(img)

        if len(data.shape) == 3:
            data_rgb = data[:, :, :3]
        else:
            data_rgb = data
            
        min_val = np.min(data_rgb)
        max_val = np.max(data_rgb)

        if max_val - min_val == 0:
            print(f"Картинка однотонная.")
            continue
            

        stretched_data = ((data_rgb.astype(np.float32) - min_val) / (max_val - min_val)) * 255.0
        updated_data = np.clip(stretched_data, 0, 255).astype(np.uint8)

        if len(data.shape) == 3:
            updated_data = np.dstack((updated_data, data[:, :, 3]))
            
        res_img = Image.fromarray(updated_data)
        new_file_path = os.path.join(output_folder, f"enhanced_{filename}")
        res_img.save(new_file_path)
        print(f" Сохранено: {new_file_path}")

print("Готово!")