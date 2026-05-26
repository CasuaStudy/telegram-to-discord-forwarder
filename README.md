# Telegram to Discord Forwarder & Auto-Translator (English)

A lightweight Python script that listens to a specific Telegram channel, **automatically translates English messages to Chinese**, and forwards both the original English text and the Chinese translation to a Discord channel via Webhook.

[中文文档向下滚动 / Scroll down for Chinese Documentation](#telegram-到-discord-消息转发器-中文)

## Features
- **Auto-Translation**: Automatically translates incoming English text into Chinese using `deep-translator` (Google Translate backend, free and stable).
- **Interactive Setup**: No need to manually create config files if you are a beginner. Just run the script and it will guide you through entering your credentials.
- **Background Execution**: Can be easily deployed on a VPS (like Ubuntu/CentOS) and run permanently in the background.

## Prerequisites
- Python 3.7+
- A Telegram account (to authenticate the bot/user session)
- A Discord server where you have permission to create Webhooks

## Installation

1. Clone or download this repository.
2. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```
   *(Note: If you encounter an `externally-managed-environment` error on newer Linux systems, you can append `--break-system-packages` to the command).*

## Usage

1. Simply run the main script:
   ```bash
   python main.py
   ```
2. **First Run Setup**: If it's your first time, the script will interactively ask you for your configuration details:
   - **Telegram API ID & HASH**: See [How to get Telegram API Credentials](#how-to-get-telegram-api-credentials) below.
   - **Telegram Channel**: The ID or username of the channel you want to listen to (e.g., `@durov`).
   - **Discord Webhook**: The URL of your Discord Webhook.
   
   *The script will automatically save these to a `.env` file for future runs.*

3. **Telegram Login**: After entering the config, the script will prompt you to enter your phone number (with country code, e.g., `+1234567890`) and the login code sent to your Telegram app.
4. Once authenticated, a `session_name.session` file is created, and it will begin forwarding messages!

## How to get Telegram API Credentials
1. Go to the [Telegram core portal](https://my.telegram.org).
2. Log in with your Telegram account.
3. Click on **API development tools**.
4. Fill out the form to create a new application. 
   - **App Title**: Anything (e.g., `MyDiscordForwarder`)
   - **Short Name**: Must be 5-32 alphanumeric characters (e.g., `forwarder2026`)
   - **Platform**: Web or Desktop
5. Click **Create application**. You will then see your **App api_id** and **App api_hash**.

*(Tip: If you encounter an "ERROR" when creating the app, try disconnecting from VPNs, or use a mobile cellular network to access the site, as Telegram strictly blocks datacenter IPs on this page.)*

---

# Telegram 到 Discord 消息转发器与自动翻译机 (中文)

一个轻量级的 Python 脚本，它可以监听指定的 Telegram 频道，**自动将截获的英文消息翻译成中文**，并通过 Webhook 将“英文原文”和“中文翻译”同时转发到您的 Discord 频道。

## 功能特点
- **自动翻译**：使用 `deep-translator`（谷歌翻译后端，免费且稳定）自动将英文文本翻译为中文。
- **交互式配置**：初学者无需手动创建配置文件。只需运行脚本，它会引导您输入所需的凭证。
- **后台运行**：可以轻松部署在 VPS（如搬瓦工 Ubuntu/CentOS）上，并实现 24 小时常驻后台运行。

## 运行环境要求
- Python 3.7+
- 一个 Telegram 账号（用于验证会话权限）
- 一个您可以创建 Webhook 的 Discord 服务器权限

## 安装步骤

1. 下载或 Clone 本项目代码到本地或服务器。
2. 安装所需的 Python 依赖包：
   ```bash
   pip install -r requirements.txt
   ```
   *(注意：如果您在较新的 Linux 系统上遇到 `externally-managed-environment` 错误，可以在命令末尾加上 `--break-system-packages` 强制安装)。*

## 使用方法

1. 直接运行主程序：
   ```bash
   python main.py
   ```
2. **首次运行配置**：如果是第一次运行，脚本会在命令行中通过问答的形式让您输入配置信息：
   - **Telegram API ID & HASH**：请参考下方的 [如何获取 Telegram API 凭证](#如何获取-telegram-api-凭证)。
   - **Telegram 频道**：您想要监听的频道 ID 或用户名（例如：`@durov`）。
   - **Discord Webhook**：您的 Discord Webhook 链接。
   
   *脚本会自动将这些信息保存在 `.env` 文件中，下次启动无需再次输入。*

3. **Telegram 登录**：配置完成后，脚本会提示您输入手机号（需带国家代码，例如中国大陆为 `+86...`，美国为 `+1...`）以及发送到您 Telegram App 上的验证码。
4. 验证成功后，当前目录下会生成一个 `session_name.session` 文件，程序将开始监听并转发消息！

## 如何获取 Telegram API 凭证
1. 访问 [Telegram 开发者核心门户](https://my.telegram.org)。
2. 使用您的 Telegram 账号登录。
3. 点击 **API development tools**。
4. 填写表单创建一个新应用：
   - **App Title (应用名称)**：随便填（如 `MyDiscordForwarder`）
   - **Short Name (简称)**：必须是 5-32 个字母或数字（如 `forwarder2026`）
   - **Platform (平台)**：选择 Web 或 Desktop
5. 点击 **Create application** (创建应用)。随后您就能在页面上看到关键的 **App api_id** 和 **App api_hash** 了。

*(提示：如果您在点击创建时遇到红色的 "ERROR" 报错，这通常是因为 Telegram 屏蔽了代理/VPN 的 IP。请尝试关闭电脑代理，或者使用手机的 4G/5G 移动网络访问该网页重新申请。)*
