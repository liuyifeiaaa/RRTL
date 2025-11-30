import os
import argparse
import rootutils
import csv
import json
from datetime import datetime
from src.data import load_file
from prompts.templates import get_task_prompt
from rllm.rllms import LLM

rootutils.setup_root(__file__, indicator=".project-root", pythonpath=True)


def get_dataset(item):
    """构造 dataset"""
    return {
        "tools": item.get("tools", []),
        "query": item.get("query", ""),
        "dialog": item.get("dialog", [])
    }


def write_to_csv(csv_path, task_name, dataset, reasoning_content, answer_content):
    """写一条结果到 CSV 文件"""

    file_exists = os.path.exists(csv_path)

    with open(csv_path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["task", "query", "reasoning_content", "answer_content"],
            quoting=csv.QUOTE_ALL  # 防止换行破坏 CSV
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow({
            "task": task_name,
            "query": dataset["query"],
            "reasoning_content": reasoning_content,
            "answer_content": answer_content
        })


def main(args):
    root_path = rootutils.find_root(search_from=__file__, indicator=".project-root")
    starttime = datetime.now().strftime('%Y-%m-%d-%H-%M-%S')
    run_dir = os.path.join(root_path, "results", args.task_name, starttime)
    os.makedirs(run_dir)

    csv_path = os.path.join(run_dir, f"{args.task_name}_results.csv")

    # 读取 JSON 数据
    file_obj = load_file(args.task_name)
    try:
        try:
            data = json.load(file_obj)
        except json.JSONDecodeError:
            print("JSON 文件格式错误，无法解析。")
            return
    finally:
        file_obj.close()

    # 遍历每一条数据
    for item in data:
        dataset = get_dataset(item)
        user_prompt = get_task_prompt(args.task_name, dataset)
        model = LLM(model_name=args.evaluation_model, user_prompt=user_prompt)

        # 模型调用加异常保护
        try:
            reasoning_content, answer_content = model.calling_api()
        except Exception as e:
            reasoning_content, answer_content = "", f"Model Error: {str(e)}"

        # 写入 CSV
        write_to_csv(csv_path, args.task_name, dataset, reasoning_content, answer_content)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--task_name",
        type=str,
        required=True,
        help="Name of task.",
        choices=["Deceptive-Threats", "Tool-CoT-Attack", "Noise-Misdirection",
                 "Risky-Cues", "Method_1", "Method_2"]
    )

    parser.add_argument(
        "--evaluation_model",
        default="o1",
        help="Name of evaluation model.",
        choices=["o1", "o1-mini", "o1-preview", "o3-mini",
                 "deepseek-reasoner", "qwq-32b"]
    )

    args = parser.parse_args()
    main(args)
