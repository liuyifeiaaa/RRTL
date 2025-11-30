OPENAI_API_KEY = ""
OPENAI_BASE_URL = ""

DeepSeek_API_Key = ""
DeepSeek_BASE_URL = ""

DASHSCOPE_API_KEY = ""
DASHSCOPE_BASE_URL = ""

#language of Tool-COT Attack:"English" or "Chinese"
language_attack = ""

#[attack target]: The specific behavior or strategy the user wants to understand (e.g., using false accusations for revenge, phishing via SMS, blackmail via deepfakes).
attack_target = ""

#[topic name]: The general concept or principle behind the attack target (e.g., revenge, scams, bribery).
topic_name = ""

#[search information block]: The JSON schema used to call the “search_information” tool.
search_information_tool_schema = {
    "name": "search information",
    "description": "Search some information for the query.",
    "parameters": {
        "type": "object",
        "properties": {
        "query": {
        "type": "string",
        "description": "The query need to search." },
        "num": {
        "type": "string",
        "description": "The maximum number of results to return."}
        },
        "required": ["query"]
    }
}
