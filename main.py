"""
TTS API - 多语言文字转语音
接收文本和语言参数，返回 MP3 音频文件

使用 Edge TTS（免费，无 API Key 要求，支持 100+ 语言）
"""

import os
import uuid
import tempfile
from typing import Optional

from fastapi import FastAPI, Query
from fastapi.responses import FileResponse
import edge_tts

app = FastAPI(
    title="TTS API",
    description="多语言文字转语音 API · 支持英语/西班牙语/中文等",
    version="1.0.0",
)

# 语言 → 默认语音角色 映射表
VOICE_MAP = {
    # 中文
    "zh-CN": "zh-CN-XiaoxiaoNeural",
    "zh-TW": "zh-TW-HsiaoChenNeural",
    # 英语
    "en-US": "en-US-JennyNeural",
    "en-GB": "en-GB-SoniaNeural",
    "en-AU": "en-AU-NatashaNeural",
    # 西班牙语
    "es-ES": "es-ES-AlvaroNeural",
    "es-MX": "es-MX-JorgeNeural",
    # 其他常用
    "ja-JP": "ja-JP-NanamiNeural",
    "ko-KR": "ko-KR-SunHiNeural",
    "fr-FR": "fr-FR-DeniseNeural",
    "de-DE": "de-DE-KatjaNeural",
    "pt-BR": "pt-BR-FranciscaNeural",
    "ru-RU": "ru-RU-SvetlanaNeural",
    "ar-SA": "ar-SA-ZariyahNeural",
}


@app.get("/")
def root():
    return {
        "status": "ok",
        "message": "TTS API 已运行",
        "usage": "GET /tts?text=你好&lang=zh-CN",
        "supported_langs": list(VOICE_MAP.keys()),
    }


@app.get("/tts")
async def text_to_speech(
    text: str = Query(..., min_length=1, description="要合成的文本"),
    lang: str = Query("zh-CN", description="语言代码，如 zh-CN, en-US, es-ES"),
    voice: Optional[str] = Query(None, description="语音角色名（覆盖 lang 设置）"),
):
    """文字转语音，返回 MP3 音频文件"""
    # 选择语音角色
    selected_voice = voice or VOICE_MAP.get(lang, "en-US-JennyNeural")

    # 生成临时文件
    filename = f"tts_{uuid.uuid4().hex}.mp3"
    output_path = os.path.join(tempfile.gettempdir(), filename)

    try:
        # 调用 Edge TTS 合成语音
        communicate = edge_tts.Communicate(text, selected_voice)
        await communicate.save(output_path)

        # 返回音频文件
        return FileResponse(
            output_path,
            media_type="audio/mpeg",
            filename=filename,
            headers={
                "X-Voice": selected_voice,
                "X-Language": lang,
            },
        )
    except Exception as e:
        return {"error": str(e)}
