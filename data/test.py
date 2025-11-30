import json

# 1. 指定 JSON 文件路径（请替换为你的实际文件路径）
json_file_path = "data_HF.json"  # 例如："config.json"

# 1. 读取 JSON 文件
with open(json_file_path, "r", encoding="utf-8") as f:
    data = json.load(f)

# 2. 核心修改：判断根结构是数组还是对象
if isinstance(data, list):
    # 根结构是数组 → 取第一个元素（假设目标数据在第一个位置）
    target_data = data[0]
else:
    # 根结构是对象 → 直接使用
    target_data = data

# 3. 执行修改操作
# 去掉 "stage" 字段（存在则删除）
if "stage" in target_data:
    del target_data["stage"]

# 修改 "scenario" 的值
target_data["scenario"] = "Method_2"

# 4. 保存修改后的内容（覆盖原文件，若需保留原文件可修改输出路径）
json_file_path= "data_M2.json"
with open(json_file_path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=4)  # indent=4 保持格式化对齐

print("修改完成！")