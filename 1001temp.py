import json
import random
import os
import SimpleITK as sitk
import nibabel as nib
import numpy as np
from collections import defaultdict


# 加载原始 JSON 文件
with open('./dataset/dataset_neck_39.json', 'r') as file:
    data = json.load(file)

train1 = data["training"]

# 加载原始 JSON 文件
with open('./dataset/dataset_neck.json', 'r') as file:
    data = json.load(file)

train2 = data["training"]
# train2p=[]
# for trainp in train2:
#     train2p.append(trainp["image"])
num=0
for trainpath in train2:
    if trainpath["image"] not in os.listdir('./data/imagesTr'):
        num+=1
        print(trainpath["image"])
print(num)