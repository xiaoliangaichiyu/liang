from PIL import Image
import os

# 打开第一张图像获取尺寸
im = Image.open(r'/com/lianxi/tools/tupian/pitu/imgs/1.jpg')
n, m = im.size  # n=宽度, m=高度


# 定义拼接的行列数
rows = 5#行
cols = 4#列

# 获取图像文件夹中的所有文件
img_dir = r'/com/lianxi/tools/tupian/pitu/imgs'
file_names = os.listdir(img_dir)
 # 过滤出图像文件（根据扩展名）
image_extensions = ['.jpg', '.jpeg', '.png', '.bmp']
image_names = [f for f in file_names if any(f.lower().endswith(ext) for ext in image_extensions)]
print(f"找到 {len(image_names)} 张图像")


# 创建新的空白图像
new_img = Image.new('RGB', (cols * m, rows * n))  # 注意：宽度=列数×单图宽度，高度=行数×单图高度

# 拼接图像
max_images = rows * cols
for i in range(rows):
    for j in range(cols):
        index = i * cols + j

        img_name = image_names[index]
        img_path = os.path.join(img_dir, img_name)

        with Image.open(img_path) as o_img:
            new_img.paste(o_img, (j * m, i * n))  # 注意：坐标是(j*m, i*n)，不是(i*m, j*n)
            print(f"已粘贴: {img_name}")


# 保存结果

new_img.save('new_img.jpg')
print("图像拼接完成，已保存为 new_img.jpg")
