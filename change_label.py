import os
import SimpleITK as sitk

path = "./data/test/labelsTs"
save_path = "./data/test/labelsTs_new"
if not os.path.exists(save_path):
    os.makedirs(save_path)
names = os.listdir(path)
for name in names:
    label = sitk.ReadImage(os.path.join(path,name))
    label_data = sitk.GetArrayFromImage(label)
    label_data[label_data == 3] = 0
    label_data[label_data == 4] = 0
    label_data[label_data == 33] = 3
    label_data[label_data == 34] = 4
    label_data[label_data == 23] = 25
    label_data[label_data == 24] = 26
    label_data[label_data == 30] = 23
    label_data[label_data == 31] = 24
    label_data[label_data == 32] = 0
    label_data[label_data == 33] = 0
    label_data[label_data == 34] = 0
    label_data[label_data == 35] = 0
    label_data[label_data == 36] = 0
    label_data[label_data == 37] = 0
    label_data[label_data == 38] = 0
    label_data[label_data == 39] = 0
    save_label = sitk.GetImageFromArray(label_data)
    save_label.SetOrigin(label.GetOrigin())
    save_label.SetSpacing(label.GetSpacing())
    save_label.SetDirection(label.GetDirection())
    sitk.WriteImage(save_label,os.path.join(save_path,name))

