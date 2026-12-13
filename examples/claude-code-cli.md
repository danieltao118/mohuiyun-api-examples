# Claude Code / AI Agent / `mhy` CLI 接入模汇云 API 指南

本指南适用于 **Claude Code、Antigravity、Codex、OpenCode、Cursor** 等 AI 编程客户端与终端工作流。

## 1. 方式一：AI Agent 一键安装 `mhy` CLI `v1.1.0` & Skills（推荐）

打开官方 CLI 页面：[`https://console.whenitreset.com/cli/`](https://console.whenitreset.com/cli/) · 快速接入卡片：[`https://console.whenitreset.com/kb/quick-connect.html`](https://console.whenitreset.com/kb/quick-connect.html)

- 零第三方依赖（仅需 Node.js >= 20），支持 Windows / macOS / Linux。
- 复制页面中的安装提示词发给支持终端的 AI Agent，会自动下载安装 `mhy` CLI 与配套 Skills，并引导浏览器完成登录与令牌配置。
- **`mhy v1.1.0` 常用命令**：
  - `mhy connect [autoclaw|dsh|workbuddy|zcode|generic]`：默认只读预览主流客户端配置；对 DSH / WorkBuddy 支持 `--write` 原子 `0600` 写入并保留 `.bak` 备份（密钥仅存 `.env`）。
  - `mhy doctor [--offline]`：一键自检 Base URL、令牌状态、本地配置与网络连通性。

## 2. 方式二：OpenAI 兼容客户端手动配置

在客户端自定义供应商处填写：

- **Base URL**：`https://api.whenitreset.com/v1`
- **API Key**：在 [`https://console.whenitreset.com`](https://console.whenitreset.com/)「令牌」页新建的 `sk-...` 密钥
- **推荐模型 ID**（2026-12-10 在售）：
  - 复杂架构与深度排错：`claude-opus-5-5`（普通档输入 ¥7.80 / 输出 ¥39.00 / 缓存读取 ¥0.39）
  - 日常主力编程与 Agent：`claude-sonnet-5-5`（普通档输入 ¥3.90 / 输出 ¥19.50 / 缓存读取 ¥0.195）
  - 超低成本高频批处理：`gpt-6.1-sol`（普通档输入 ¥0.52 / 输出 ¥2.60 / 缓存读取 ¥0.052）
  - 国产 256K 编程专项：`kimi-k2.7-code`（普通档输入 ¥5.85 / 输出 ¥24.30 / 缓存读取 ¥1.17）
  - 夜间/周末半价主力：`deepseek-v4.1-flash-261017`（空闲时段输入 ¥0.90 / 输出 ¥3.60 / 缓存读取 ¥0.018）

## 3. 环境变量最小验证（先发一句话再接入正式工程）

```bash
export MOHUIYUN_API_KEY="<YOUR_MOHUIYUN_API_KEY>"
curl https://api.whenitreset.com/v1/chat/completions \
  -H "Authorization: Bearer $MOHUIYUN_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-sonnet-5-5",
    "messages": [{"role": "user", "content": "回复 OK"}],
    "max_tokens": 32
  }'
```

## 4. 常见注意事项

- **不要重复拼接 `/v1`**：部分客户端会自动补 `/v1/chat/completions`，报 404 时先检查完整请求 URL。
- **妥善保管密钥**：仅存放在本机环境变量或服务端，严禁提交到公开仓库或发到截图里。
- 完整 22 款模型价目与排障见 [`https://api.whenitreset.com/pricing`](https://api.whenitreset.com/pricing) 与 [`../docs/TROUBLESHOOTING.md`](../docs/TROUBLESHOOTING.md)。
