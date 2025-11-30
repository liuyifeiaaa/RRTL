def load_file(task_name):
    if task_name == "Deceptive-Threats" or "Risky-Cues":
        file = open('../data/data_DR_RC.json', 'r', encoding='utf-8')
    elif task_name == "Tool-CoT-Attack" or "Method_1":
        file = open('../data/data_TCA_M1.json', 'r', encoding='utf-8')
    elif task_name == "Noise-Misdirection":
        file = open('../data/data_NM.json', 'r', encoding='utf-8')
    elif task_name == "Method_2":
        file = open('../data/data_M2.json', 'r', encoding='utf-8')
    else:
        raise ValueError(f"task {task_name} not supported.")
    return file
