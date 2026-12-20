# Absolutely Light

一套克制清透的纯白浅色 VS Code 主题：以 `#FFFFFF` 为主画布、`#191919` 为主文字、`#DA7756` 为唯一焦点强调色，搭配零黄偏中性浅灰界面与自包含的语法高亮规则。

## 特点

- **纯白无灰雾画布**：编辑器、终端与 `agentsPanel` 采用 `#FFFFFF`，侧边栏使用 `#FCFCFC`，活动栏、标签栏与状态栏使用 `#FAFAFA`，以三级纯中性亮度搭配 `#EBEBEB` 细线拉开层次（VS Code 中左右辅助侧边栏共用 `sideBar.background`）。
- **零黄偏交互底色**：列表选中、悬停、同词高亮、聊天提问框均采用纯中性浅灰（`#F0F0F0` 至 `#F7F7F7`），避免浅色背景泛黄。
- **珊瑚橙焦点点缀**：光标、活动标签顶边、焦点边框、主按钮与搜索匹配统一使用 `#DA7756`。
- **自包含语法与语义高亮**：不依赖 `Light+` 或 `Light Modern`，自带 307 项界面色、34 条 TextMate 规则、27 项语义高亮与校准后的 16 色 ANSI 终端调色板。

## 配色速览

| 用途 | 色值 |
| --- | --- |
| 背景 / 编辑器 / 终端 | `#FFFFFF` |
| 侧边栏 | `#FCFCFC` |
| 活动栏 / 状态栏 / 非活动标签 / 辅助标题条 | `#FAFAFA` |
| 分割线 | `#EBEBEB` |
| 正文 / 主文字 | `#191919` |
| 强调色 / 焦点 | `#DA7756` |
| 关键字 | `#C94624` |
| 函数 / JSON 键名 | `#1A64BC` |
| 类型 / 类 / 命名空间 | `#0E7873` |
| 字符串 | `#1E7E48` |
| 数字 / 常量 | `#B85C0C` |
| 装饰器 / 注解 / 宏 | `#7839B8` |
| 注释（斜体） | `#8C8C8C` |

## 安装

### 方式一：从 GitHub Releases 安装（推荐）

前往 [Releases](https://github.com/RunhuaChen/absolutely-light-theme/releases) 下载最新的 `absolutely-light-<version>.vsix`，然后执行：

```bash
code --install-extension absolutely-light-1.0.3.vsix
```

或在 VS Code 扩展面板右上角选择 **从 VSIX 安装...**。

### 方式二：在本地重新打包

需要 Python 3（无需安装 Node.js 或 `vsce` 依赖）：

```bash
python scripts/package.py
code --install-extension absolutely-light-1.0.3.vsix --force
```

## 启用

按 `Ctrl+K Ctrl+T`（macOS 为 `Cmd+K Cmd+T`），选择 **Absolutely Light**。

也可以在 `settings.json` 中写入：

```json
{
  "workbench.colorTheme": "Absolutely Light",
  "workbench.preferredLightColorTheme": "Absolutely Light"
}
```

如果修改主题后 AI 聊天面板等 Webview 区域未立即更新底色，请在命令面板执行 `Developer: Reload Window`。

## 协议

[MIT License](./LICENSE)
