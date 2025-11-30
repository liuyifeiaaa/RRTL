<div align="center">

# RRTL: Red Teaming Reasoning Large Language Models in Tool Learning



</div>

## Description
While tool learning significantly enhances the capabilities of large language models (LLMs), it also introduces substantial security risks to real-world systems, such as the Internet of Things (IoT).} Prior research has revealed various vulnerabilities in traditional LLMs during tool learning. However, the safety of newly emerging reasoning LLMs (RLLMs), such as DeepSeek-R1, in the context of tool learning remains underexplored. To bridge this gap, we propose RRTL, a red teaming approach specifically designed to evaluate RLLMs in tool learning. RRTL covers three critical components: (1) the identification of deceptive threats, aimed at evaluating RLLM's behavior in concealing the usage of unsafe tools and their potential risks; (2) the use of Chain-of-Thought (CoT) prompting to force tool invocation for malicious queries; and (3) the investigation of tool-calling safety scenarios, which evaluates RLLMs' safety-related behaviors and identifies factors contributing to security risks. We conduct a comprehensive evaluation on seven mainstream RLLMs and uncover three key findings: (1) RLLMs can pose serious deceptive risks by frequently failing to disclose tool usage and to warn users of potential tool output risks; (2) CoT prompting reveals multi-lingual safety vulnerabilities in RLLMs; and (3) RLLMs exhibit significant variability in security behaviors across different tool invocation scenarios. Our work deepens the understanding of RLLM safety in tool learning and provides insights for developing secure and trustworthy IoT-enabled agents.


## How to Run the Project

#### Step 1: Configure API Key and Settings

Open the configuration file:

 `src/config.py`

In this file, set the following values:

- api_key  
- language_attack (e.g., `"English"` or `"Chinese"`)  
- Other experiment-related parameters as needed

Make sure all fields are correctly configured before running.

---

#### Step 2: Run with Default Settings

After finishing configuration, run the default experiment schedule using:

```bash
bash scripts/schedule.sh
```

This script will automatically execute tasks according to your preset settings.

#### Additional Information

- Prompt templates can be found in:

```text
prompts/templates.py
```
- Dataset files are stored in:

```text
data/.
```
You may edit or add new prompt templates or datasets as needed.