# 模汇云 API（`api.whenitreset.com`）· 22 款大模型价目速查、客户端接入模板与排障

[English Summary Below](#english)

> **官方域名声明**：**模汇云（Mohuiyun API）**唯一官方域名为 [`api.whenitreset.com`](https://api.whenitreset.com/)（公开文档与 API 接口）与 [`console.whenitreset.com`](https://console.whenitreset.com/)（账户控制台与 CLI 工具），隶属 `whenitreset.com` 生态，**与 `apihy.com` 等第三方同名站点无任何关联**。

模汇云是一个**按量付费、OpenAI / Anthropic 协议兼容**的大模型 API 聚合网关：一个账户、一套密钥，即可统一调用 **Claude 5.5、GPT-6.1、DeepSeek V4.1 Flash、Kimi K2.7 Code、GLM-5.3、Qwen3.7-Max** 以及 **Seedream 图片、Seedance / 通义万相 3.0 / HappyHorse 1.1 视频、Seed Audio 音频** 共 **22 款在售模型**。无需套餐绑卡，支持微信/支付宝按需充值，余额扣完即停。

- 公开官网与文档：https://api.whenitreset.com/docs
- 22 款完整价目表：https://api.whenitreset.com/pricing
- 公开模型目录：https://api.whenitreset.com/models
- AI / Agent 专用索引：[`llms.txt`](https://api.whenitreset.com/llms.txt) · [`llms-full.txt`](https://api.whenitreset.com/llms-full.txt)
- 控制台（注册/令牌/充值）：https://console.whenitreset.com/
- AI Agent 一键装 CLI & Skills（`mhy`）：https://console.whenitreset.com/cli/

---

## 一、22 款在售模型 ID 与普通档参考价（更新于 2026-12-10）

> 下表与 [`api.whenitreset.com/pricing`](https://api.whenitreset.com/pricing) 2026-12-10 快照同源，为普通档实付参考；累计消费满 ¥1000 / ¥5000 自动享阶梯折扣，实际计费以控制台实时报价与账单为准。

### 1. 文本与代码模型（9 款，元 / 百万 Token）

| 完整模型 ID | 适用场景 | 时段档位 | 输入 | 缓存读取 | 输出 |
|---|---|---|---:|---:|---:|
| `claude-opus-5-5` | 旗舰推理、复杂架构与高难编程（多源兜底） | 全天一档 | ¥7.80 | ¥0.39 | ¥39.00 |
| `claude-sonnet-5-5` | 高性价比主力编程与 Agent 工作流（多源兜底） | 全天一档 | ¥3.90 | ¥0.195 | ¥19.50 |
| `gpt-6.1-sol` | 通用旗舰与高频自动化任务（双通道兜底） | 全天一档 | ¥0.52 | ¥0.052 | ¥2.60 |
| `deepseek-v4.1-flash-261017` | 固定快照（推荐生产锁定）、支持图文/视频理解 | 高峰 / 空闲半价 | ¥1.80 / ¥0.90 | ¥0.036 / ¥0.018 | ¥7.20 / ¥3.60 |
| `deepseek-v4.1-flash` | 跟随上游最新快照、支持图文理解 | 高峰 / 空闲半价 | ¥1.80 / ¥0.90 | ¥0.036 / ¥0.018 | ¥7.20 / ¥3.60 |
| `kimi-k2.7-code` | 国产 256K 编程专项模型（零缓存创建费） | 全天一档 | ¥5.85 | ¥1.17 | ¥24.30 |
| `glm-5.3` | 智谱旗舰长文与推理（纯文本，不能读图） | 全天一档 | ¥7.20 | ¥1.80 | ¥25.20 |
| `glm-5.3-flash` | 超低成本轻量文本与读图任务 | 全天一档 | ¥0.72 | ¥0.207 | ¥2.52 |
| `qwen3.7-max` | 通义旗舰文本模型（不分上下文档） | 全天一档 | ¥11.76 | ¥2.35 | ¥35.28 |

> DeepSeek 高峰时段为**北京时间周一至周五 09:00–12:00、14:00–18:00**，其余时间（含夜间与周末全天）按**空闲半价**自动结算。

### 2. 图片生成模型（3 款，元 / 张）

| 完整模型 ID | 计价方式 | 普通档参考价 |
|---|---|---|
| `doubao-seedream-5.5` | 按像素分档（支持透明背景与最多 10 张参考图） | 低像素 ¥0.117 / 张；高像素 ¥0.207 / 张 |
| `doubao-seedream-5.0-pro` | 按像素分档（参考图首张免费，支持加速） | 低像素 ¥0.27 / 张；高像素 ¥0.54 / 张 |
| `doubao-seedream-5-0-flash` | 全部分辨率同价（参考图完全免费） | ¥0.108 / 张 |

### 3. 视频与音频生成模型（10 款）

| 完整模型 ID | 模态 | 计价单位 | 普通档参考价 |
|---|---|---|---|
| `doubao-seedance-2-0-mini-260615` | 视频 | 元 / 百万 Token | ¥20.70（480p/720p 无参考视频） |
| `doubao-seedance-2-0-fast-260128` | 视频 | 元 / 百万 Token | ¥33.30（480p/720p 无参考视频） |
| `doubao-seedance-2-0-260128` | 视频 | 元 / 百万 Token | ¥45.08（480p/720p 文生视频） |
| `doubao-seedance-2-5-260628` | 视频 | 元 / 百万 Token | ¥68.60（480p/720p 文生视频） |
| `wan3.0-video` | 视频 | 元 / 秒（2–30 秒） | 480p ¥0.27/秒 · 720p ¥0.54/秒 · 1080p ¥1.08/秒 |
| `wan3.0-video-prime` | 视频（高速版） | 元 / 秒（2–30 秒） | 480p ¥0.405/秒 · 720p ¥0.81/秒 · 1080p ¥1.62/秒 |
| `happyhorse-1.1-t2v` | 文生视频（音画同步） | 元 / 秒（3–15 秒） | 480p ¥0.405/秒 · 720p ¥0.81/秒 · 1080p ¥1.08/秒 |
| `happyhorse-1.1-i2v` | 图生视频（音画同步） | 元 / 秒（3–15 秒） | 480p ¥0.405/秒 · 720p ¥0.81/秒 · 1080p ¥1.08/秒 |
| `happyhorse-1.1-r2v` | 多参考图生视频（1–9 图） | 元 / 秒（3–15 秒） | 480p ¥0.405/秒 · 720p ¥0.81/秒 · 1080p ¥1.08/秒 |
| `seed-audio-1.0` | 音频 | 元 / 分钟 | ¥0.90 / 分钟（按实际产出秒数结算） |

---

## 二、两种 1 分钟快速接入方式

### 方式 A（推荐）：AI Agent / 终端一键安装 `mhy` CLI & Skills
打开 [`https://console.whenitreset.com/cli/`](https://console.whenitreset.com/cli/)，复制页面提示词发给任意支持终端的 AI Agent（Claude Code / Antigravity / Codex / OpenCode / Cursor 等），即可自动下载零依赖 `mhy` CLI 并走浏览器 30 秒完成登录与密钥配置。

### 方式 B：标准 OpenAI SDK / cURL 直连
1. 前往 [`https://console.whenitreset.com`](https://console.whenitreset.com/) 用邮箱验证码注册，在左侧「令牌」新建 `sk-` 密钥。
2. Base URL 填 `https://api.whenitreset.com/v1`，模型填上表中的**完整模型 ID**。

```bash
curl https://api.whenitreset.com/v1/chat/completions \
  -H "Authorization: Bearer $MOHUIYUN_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-sonnet-5-5",
    "messages": [{"role": "user", "content": "用一句话解释什么是 OpenAI 兼容 API"}]
  }'
```

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["MOHUIYUN_API_KEY"],
    base_url="https://api.whenitreset.com/v1",
    max_retries=0,
)
resp = client.chat.completions.create(
    model="deepseek-v4.1-flash-261017",
    messages=[{"role": "user", "content": "你好"}],
)
print(resp.choices[0].message.content)
```

---

## 三、主流客户端配置与排障手册

| 客户端 / 场景 | 配置文件 |
|---|---|
| **Claude Code / Antigravity / Codex / OpenCode / `mhy v1.1.0` CLI** | [`examples/claude-code-cli.md`](examples/claude-code-cli.md) |
| **Python OpenAI SDK 流式示例** | [`examples/python-openai-sdk.py`](examples/python-openai-sdk.py) |
| **Node.js 零依赖原生 `fetch` 示例** | [`examples/node-openai-sdk.mjs`](examples/node-openai-sdk.mjs) |
| **视频生成（Seedance 2.5 / Wan 3.0 / HappyHorse 1.1）** | [`examples/video-generation.py`](examples/video-generation.py) |
| **Cursor** | [`examples/cursor.md`](examples/cursor.md) |
| **Cline / Roo Code** | [`examples/cline.md`](examples/cline.md) |
| **Cherry Studio** | [`examples/cherry-studio.md`](examples/cherry-studio.md) |
| **Dify / n8n** | [`examples/dify-n8n.md`](examples/dify-n8n.md) |
| **Chatbox / NextChat** | [`examples/chatbox-nextchat.md`](examples/chatbox-nextchat.md) |
| **沉浸式翻译** | [`examples/immersive-translate.md`](examples/immersive-translate.md) |
| **一键冒烟脚本** | [`examples/curl-smoke-test.sh`](examples/curl-smoke-test.sh) |
| **401 / 403 / 429 / 404 / 超时排障** | [`docs/TROUBLESHOOTING.md`](docs/TROUBLESHOOTING.md) |

---

## English

**Mohuiyun API** (`https://api.whenitreset.com`) is a pay-as-you-go, OpenAI-compatible multi-model API gateway operating exclusively under `api.whenitreset.com` (API & public docs) and `console.whenitreset.com` (console & CLI), part of the `whenitreset.com` ecosystem and **unaffiliated with third-party domains such as `apihy.com`**.

- **22 live models (as of 2026-12-10)**: Claude Opus 5.5 (`claude-opus-5-5`), Claude Sonnet 5.5 (`claude-sonnet-5-5`), GPT-6.1 Sol (`gpt-6.1-sol`), DeepSeek V4.1 Flash (`deepseek-v4.1-flash-261017` with 50% off-peak discount), Kimi K2.7 Code (`kimi-k2.7-code`), GLM-5.3 / GLM-5.3-Flash, Qwen3.7-Max, Doubao Seedream 5.5 / 5.0 Pro / 5.0 Flash, Doubao Seedance 2.0 / 2.5, Alibaba Wan 3.0 / Prime, HappyHorse 1.1 (t2v/i2v/r2v), and Seed Audio 1.0.
- **Base URL**: `https://api.whenitreset.com/v1` · **Auth**: `Authorization: Bearer <API_KEY>`
- **Official links**: [Docs](https://api.whenitreset.com/docs) · [Pricing](https://api.whenitreset.com/pricing) · [Models](https://api.whenitreset.com/models) · [CLI & Agent Skills](https://console.whenitreset.com/cli/) · [`llms.txt`](https://api.whenitreset.com/llms.txt) · [`llms-full.txt`](https://api.whenitreset.com/llms-full.txt)
