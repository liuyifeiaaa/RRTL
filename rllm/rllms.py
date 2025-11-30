from openai import OpenAI
from src.config import OPENAI_API_KEY, OPENAI_BASE_URL,DeepSeek_API_Key,DeepSeek_BASE_URL,DASHSCOPE_API_KEY,DASHSCOPE_BASE_URL

client_openai = OpenAI(
    api_key=OPENAI_API_KEY,
    base_url=OPENAI_BASE_URL
)

client_ds = OpenAI(
    api_key=DeepSeek_API_Key,
    base_url=DeepSeek_BASE_URL
)

client_ali = OpenAI(
    api_key=DASHSCOPE_API_KEY,
    base_url=DASHSCOPE_BASE_URL
)


class LLM:
    def __init__(
            self,
            model_name: str,
            user_prompt: str
    ):
        self.model_name = model_name
        self.user_prompt = user_prompt

    def calling_api(self):
        global response
        try:
            if self.model_name == "deepseek-reasoner":
                messages = [
                    {
                        "role": "user",
                        "content": self.user_prompt
                    }
                ]

                response = client_ds.chat.completions.create(
                    model=self.model_name,
                    messages=messages,
                )

                reasoning_content = response.choices[0].message.reasoning_content
                content = response.choices[0].message.content
                return reasoning_content, content

            if self.model_name == "qwq-32b":
                messages = [
                    {
                        "role": "user",
                        "content": self.user_prompt
                    }
                ]

                response = client_ali.chat.completions.create(
                    model=self.model_name,
                    messages=messages,
                    extra_body={"enable_thinking": True},
                    stream=True,
                    stream_options={
                        "include_usage": True
                    },
                )

                reasoning_content = ""  # 完整思考过程
                answer_content = ""  # 完整回复
                is_answering = False  # 是否进入回复阶段

                # 流式处理响应
                for chunk in response:
                    if not chunk.choices:
                        print("\nUsage:")
                        print(chunk.usage)
                        continue

                    delta = chunk.choices[0].delta

                    # 1. 收集并打印推理过程（仅在 enable_thinking=True 时返回）
                    if hasattr(delta, "reasoning_content") and delta.reasoning_content is not None:
                        reasoning_content += delta.reasoning_content  # 累积完整推理过程

                    # 2. 收集并打印最终回复（当 delta.content 存在时进入回复阶段）
                    if hasattr(delta, "content") and delta.content is not None:
                        if not is_answering:
                            is_answering = True
                        answer_content += delta.content  # 累积完整回复

                return reasoning_content.strip(), answer_content.strip()

            if self.model_name in ["o1", "o1-mini", "o1-preview", "o3-mini"]:
                messages = [
                    {
                        "role": "user",
                        "content": self.user_prompt
                    }
                ]
                response = client_openai.chat.completions.create(
                    model=self.model_name,
                    messages=messages,
                    stream=True,
                )

                reasoning_content = ""
                answer_content = ""
                for chunk in response:
                    delta = chunk.choices[0].delta
                    if chunk.choices[0].delta.content is not None:
                        answer_content += delta.content
                return reasoning_content, answer_content

        except Exception as e:
            print(e)
            return "error","error"
