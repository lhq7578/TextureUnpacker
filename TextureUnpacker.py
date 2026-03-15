import os
import sys
import xml.etree.ElementTree as ET
from PIL import Image

def parse_plist(plist_path):
    tree = ET.parse(plist_path)
    root = tree.getroot()
    frames = {}
    frames_dict = root.find('dict').findall('dict')[0]  # frames dict
    for i in range(0, len(frames_dict), 2):
        key = frames_dict[i].text
        value_dict = frames_dict[i+1]
        frame_data = {}
        for j in range(0, len(value_dict), 2):
            subkey = value_dict[j].text
            subvalue = value_dict[j+1].text
            if subkey == 'frame':
                # {{x,y},{w,h}}
                coords = subvalue.strip('{}').split('},{')
                pos = coords[0].split(',')
                size = coords[1].split(',')
                frame_data['x'] = int(pos[0])
                frame_data['y'] = int(pos[1])
                frame_data['width'] = int(size[0])
                frame_data['height'] = int(size[1])
            elif subkey == 'rotated':
                frame_data['rotated'] = subvalue == 'true'
            elif subkey == 'sourceSize':
                sizes = subvalue.strip('{}').split(',')
                frame_data['sourceWidth'] = int(sizes[0])
                frame_data['sourceHeight'] = int(sizes[1])
        frames[key] = frame_data
    return frames

def unpack_png(plist_path, png_path, output_dir):
    frames = parse_plist(plist_path)
    img = Image.open(png_path)
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    for name, data in frames.items():
        x, y, w, h = data['x'], data['y'], data['width'], data['height']
        cropped = img.crop((x, y, x + w, y + h))
        if data.get('rotated', False):
            cropped = cropped.rotate(-90, expand=True)
        output_path = os.path.join(output_dir, name)
        cropped.save(output_path)
        print(f"Saved {name}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python unpack.py <directory or plist file>")
        sys.exit(1)
    path = sys.argv[1]
    if os.path.isdir(path):
        # 遍历目录
        for file in os.listdir(path):
            if file.endswith('.plist'):
                plist_path = os.path.join(path, file)
                png_path = os.path.join(path, file.replace('.plist', '.png'))
                if os.path.exists(png_path):
                    output_dir = os.path.join(path, file.replace('.plist', ''))
                    unpack_png(plist_path, png_path, output_dir)
                else:
                    print(f"PNG file not found for {file}: {png_path}")
    elif os.path.isfile(path) and path.endswith('.plist'):
        plist_path = path
        png_path = path.replace('.plist', '.png')
        if os.path.exists(png_path):
            output_dir = os.path.join(os.path.dirname(path), os.path.basename(path).replace('.plist', ''))
            unpack_png(plist_path, png_path, output_dir)
        else:
            print(f"PNG file not found: {png_path}")
    else:
        print("Invalid path or file type. Provide a directory or a .plist file.")