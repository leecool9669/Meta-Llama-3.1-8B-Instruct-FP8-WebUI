import json
import time

import gradio as gr


def mock_generate(prompt: str, system_prompt: str, max_new_tokens: int, temperature: float, top_p: float):
    """占位推理：不下载、不加载权重，仅做前端流程演示。"""
    prompt = (prompt or "").strip()
    system_prompt = (system_prompt or "").strip()

    meta = {
        "backend": "mock",
        "note": "本项目 WebUI 只演示交互与可视化，不在本地下载/加载 FP8 权重。",
        "timestamp": int(time.time()),
        "generation_config": {
            "max_new_tokens": int(max_new_tokens),
            "temperature": float(temperature),
            "top_p": float(top_p),
        },
    }

    if not prompt:
        return "（请输入提示词后再生成）", json.dumps(meta, ensure_ascii=False, indent=2)

    reply = (
        "下面给出一个占位式回答，用于验证 WebUI 的端到端显示：\n\n"
        f"【system】{system_prompt or '（空）'}\n"
        f"【user】{prompt}\n\n"
        "【assistant】（此处应为模型输出。为了避免下载大体积权重，本仓库不在本地执行真实推理。）"
    )
    return reply, json.dumps(meta, ensure_ascii=False, indent=2)


def build_demo() -> gr.Blocks:
    with gr.Blocks(title="Meta-Llama-3.1-8B-Instruct-FP8 WebUI（占位演示）") as demo:
        gr.Markdown(
            """
            # Meta-Llama-3.1-8B-Instruct-FP8 WebUI（占位演示）

            本界面用于展示**模型调用流程的交互形态**与**结果可视化布局**。为节省时间与磁盘空间，默认不下载 FP8 权重文件；
            如需接入真实推理，可在后续将 `mock_generate` 替换为 Transformers/vLLM 等后端实现。
            """.strip()
        )

        with gr.Row():
            with gr.Column(scale=1):
                system_prompt = gr.Textbox(
                    label="System Prompt",
                    value="You are a helpful assistant.",
                    lines=4,
                )
                prompt = gr.Textbox(label="User Prompt", placeholder="请输入问题或指令…", lines=6)

                with gr.Row():
                    max_new_tokens = gr.Slider(16, 2048, value=256, step=1, label="max_new_tokens")

                with gr.Row():
                    temperature = gr.Slider(0.0, 2.0, value=0.7, step=0.01, label="temperature")
                    top_p = gr.Slider(0.0, 1.0, value=0.9, step=0.01, label="top_p")

                run = gr.Button("生成（占位）", variant="primary")

            with gr.Column(scale=1):
                output = gr.Textbox(label="Model Output（可视化展示）", lines=14)
                meta = gr.Code(label="Run Meta（JSON）", language="json")

        run.click(
            fn=mock_generate,
            inputs=[prompt, system_prompt, max_new_tokens, temperature, top_p],
            outputs=[output, meta],
        )

    return demo


if __name__ == "__main__":
    demo = build_demo()
    demo.queue().launch(server_name="127.0.0.1", server_port=7860)
