# -*- coding: utf-8 -*-
"""重叠语音检测（Overlapped Speech Detection）WebUI 演示（不加载真实模型）。"""
from __future__ import annotations

import gradio as gr


def fake_load_model():
    """模拟加载模型，实际不下载权重，仅用于界面演示。"""
    return "模型状态：重叠语音检测管道已就绪（演示模式，未加载真实权重）"


def fake_detect(audio):
    """模拟重叠语音检测并返回时间线与说明。"""
    if audio is None:
        return "请上传一段音频（如 WAV）进行重叠语音检测。\n\n加载真实模型后，将在此显示各重叠片段的起止时间。", ""
    lines = [
        "【演示模式】未加载模型，以下为示例输出格式：",
        "",
        "重叠语音片段（示例）：",
        "  片段 1: 0.50 s – 2.30 s",
        "  片段 2: 5.10 s – 6.80 s",
        "  片段 3: 12.00 s – 14.20 s",
        "",
        "加载 pyannote/overlapped-speech-detection 后，将在此显示真实的时间线（timeline）及 support 区间。",
    ]
    return "\n".join(lines), "已接收音频；演示模式下不执行真实推理，仅展示结果格式。"


def build_ui():
    with gr.Blocks(title="重叠语音检测 WebUI") as demo:
        gr.Markdown("## 重叠语音检测 · WebUI 演示")
        gr.Markdown(
            "本界面以交互方式展示基于 pyannote.audio 的重叠语音检测模型的典型使用流程，"
            "包括模型加载状态与音频检测结果（重叠片段时间线）展示。"
        )

        with gr.Row():
            load_btn = gr.Button("加载模型（演示）", variant="primary")
            status_box = gr.Textbox(label="模型状态", value="尚未加载", interactive=False)
        load_btn.click(fn=fake_load_model, outputs=status_box)

        with gr.Tabs():
            with gr.Tab("重叠语音检测"):
                gr.Markdown("上传音频（如 WAV），模型将输出重叠语音片段的起止时间（当前为演示模式）。")
                audio_in = gr.Audio(label="输入音频", type="filepath")
                text_out = gr.Textbox(label="重叠片段时间线", lines=12, interactive=False)
                summary_out = gr.Textbox(label="检测说明", lines=2, interactive=False)
                run_btn = gr.Button("执行检测（演示）")
                run_btn.click(
                    fn=fake_detect,
                    inputs=audio_in,
                    outputs=[text_out, summary_out],
                )

        gr.Markdown(
            "---\n*说明：当前为轻量级演示界面，未实际下载与加载重叠语音检测模型参数。*"
        )

    return demo


def main():
    app = build_ui()
    app.launch(server_name="127.0.0.1", server_port=7860, share=False)


if __name__ == "__main__":
    main()
