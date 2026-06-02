# TTS API

多语言文字转语音 API，基于 Edge TTS（免费，无需 API Key）。

## 支持的语音

| 语言 | 语言代码 | 示例语音 |
|------|---------|---------|
| 中文（普通话） | zh-CN | zh-CN-XiaoxiaoNeural |
| 中文（台湾） | zh-TW | zh-TW-HsiaoChenNeural |
| 英语（美国） | en-US | en-US-JennyNeural |
| 英语（英国） | en-GB | en-GB-SoniaNeural |
| 西班牙语 | es-ES | es-ES-AlvaroNeural |
| 西班牙语（墨西哥） | es-MX | es-MX-JorgeNeural |
| 日语 | ja-JP | ja-JP-NanamiNeural |
| 韩语 | ko-KR | ko-KR-SunHiNeural |
| 法语 | fr-FR | fr-FR-DeniseNeural |
| 德语 | de-DE | de-DE-KatjaNeural |

## API 调用

```
GET /tts?text=要转换的文字&lang=zh-CN
```

参数：
- `text`：要合成的文本（必填）
- `lang`：语言代码（可选，默认 zh-CN）
- `voice`：语音角色名（可选，覆盖 lang 设置）

返回：MP3 音频文件
