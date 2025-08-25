import os
import xml.etree.ElementTree as ET
from PIL import Image, ImageDraw

def create_masks_from_xml_crop(xml_path, crop_xywh, output_dir, renk):
    x, y, w, h = crop_xywh
    x_min, y_min = x, y
    x_max, y_max = x + w, y + h

    tree = ET.parse(xml_path)
    root = tree.getroot()

    os.makedirs(output_dir, exist_ok=True)

    xml_dir = os.path.dirname(xml_path)

    for image_tag in root.findall('image'):
        image_name = image_tag.attrib['name']
        width = int(image_tag.attrib['width'])
        height = int(image_tag.attrib['height'])

        image_path = os.path.join(xml_dir, image_name)
        if not os.path.exists(image_path):
            print(f" Uyarı: Görsel bulunamadı: {image_path}")
            continue

        base_name = os.path.splitext(image_name)[0]
        obj_idx = 0

        label_list=[]
        renk= {key: None for key in my_list}

        renk = {key: (random.randint(0, 255),
                 random.randint(0, 255),
                 random.randint(0, 255)) for key in my_list}

        for polygon_tag in image_tag.findall('polygon'):
            label = polygon_tag.attrib.get('label', 'unknown')
            label_list.append(label)
            points_str = polygon_tag.attrib['points']
            original_points = [
                tuple(map(float, point.split(',')))
                for point in points_str.strip().split(';')
            ]

            in_crop = any(x_min <= px <= x_max and y_min <= py <= y_max for px, py in original_points)
            if not in_crop:
                continue

            cropped_points = [(px - x_min, py - y_min) for px, py in original_points]

            mask_img = Image.new("RGB", (w, h), (0, 0, 0))
            #draw = ImageDraw.Draw(mask_img)
            #draw.polygon(cropped_points, fill=renk[obj_idx % len(renk)])

            mask_filename = f"{base_name}_crop_obj{obj_idx+1}_{label}_mask.png"
            mask_path = os.path.join(output_dir, mask_filename)
            mask_img.save(mask_path)
            print(f"Maske kaydedildi: {mask_filename}")
            obj_idx += 1

        image = Image.open(image_path)
        #cropped_img = image.crop((x_min, y_min, x_max, y_max))
        cropped_filename = f"{base_name}_cropped.png"
       # cropped_img.save(os.path.join(output_dir, cropped_filename))
       # print(f"Crop görüntü kaydedildi: {cropped_filename}")


create_masks_from_xml_crop(
    xml_path="C:\\Users\\EKİN\\Downloads\\multiple segmentasyon\\annotations.xml",

    crop_xywh = (500, 300 ,615,615),
   

    output_dir="C:\\Users\\EKİN\\Downloads\\multiple segmentasyon",
    renk=[(0, 0, 255), (255, 255, 0), (255, 0, 0)
,(0, 255, 0),(128, 0, 128)])"""
import random

my_list=["a","b","c","d"]
renk= {key: None for key in my_list}
renk = {key: (random.randint(0, 255),
            random.randint(0, 255),
            random.randint(0, 255)) for key in my_list}

print(renk)