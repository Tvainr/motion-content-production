# 动效内容制作 · Motion Content Production

给 Codex 一个动效参考，沿用同一版效果制作四类本地内容：

- 知识库文章：可操作预览、中英文复刻提示词、Web/Swift 源码。
- 30–40 秒竖屏短视频：1080×1920、30fps、MP4 和纯播放预览。
- 旁白文案：适合直接粘贴 MiniMax；提供配音后按原速对齐。
- 小红书封面：1080×1440、统一品牌排版，可单独输出无字背景。

支持完整流程，也支持只做其中一项或更新已有案例。默认本地生成，部署知识库、推送代码和社交平台发帖按当次指令单独执行。

## 安装

这个仓库是私有仓库，安装账号须有读取权限。

在 Codex 中使用 Skill Installer：

> 使用 skill-installer，从 Tvainr/motion-content-production 仓库安装 skills/motion-content-production。

或通过已登录的 GitHub CLI 克隆后，将 `skills/motion-content-production` 整个目录复制到自己的 `$CODEX_HOME/skills/`；未设置 `CODEX_HOME` 时使用 `~/.codex/skills/`。保留已有同名 Skill，更新前先备份并核对差异。

安装后在下一轮对话中调用：

> 用 $motion-content-production，把这个动效做成知识库文章、30–40 秒短视频、旁白和封面，先不发布。

部分任务示例：

> 用 $motion-content-production，只复刻这个交互，先给我本地预览。

> 用 $motion-content-production，为这篇动效生成小红书封面，再单独导出纯背景。

## 使用条件与边界

这是 Codex 的制作流程与规范，需要当前环境具备对应文件、浏览器、图像生成及视频渲染工具。完整知识库集成还需要目标项目；没有项目时会先生成独立本地预览和文章稿，明确待接入项。

旁白默认输出文本。未提供/生成语音时，视频明确标为无配音版。素材与工具访问失败时报告具体阻碍，保留已完成结果，不把待处理步骤说成完成。

视频通常使用 Node.js、Remotion 和 FFmpeg；图像生成依赖当前可用 ImageGen 工具。Python 3 与 ffprobe 用于附带的文件规格检查。实际制作由 Codex 按当前工具能力执行。

## 修改自己的规范

| 文件 | 负责内容 |
| --- | --- |
| [SKILL.md](skills/motion-content-production/SKILL.md) | 入口、范围、完整流程和交付检查 |
| [article.md](skills/motion-content-production/references/article.md) | 知识库结构、提示词、源码、会员解锁 |
| [video-and-narration.md](skills/motion-content-production/references/video-and-narration.md) | 五段结构、文案语气、音画节奏 |
| [cover.md](skills/motion-content-production/references/cover.md) | 居中 Logo、两行粗标题、动效主视觉 |
| [local-project.md](skills/motion-content-production/references/local-project.md) | 目标项目的模板发现和接入位置 |

`assets/` 保留作者确认的封面、成片和品牌 Logo。它们用于本系列的风格参考，不是所有新案例的素材，也不构成素材或品牌的额外授权。不要把所有动效都变成霓虹玻璃。

## 文件规格检查

```sh
python3 skills/motion-content-production/scripts/verify_delivery.py \
  --video /path/to/video.mp4 \
  --cover /path/to/cover.png \
  --article /path/to/article.md \
  --narration /path/to/narration.txt
```

部分交付可只传相关文件。检查涵盖视频格式、时长、分辨率、帧率、封面尺寸和文本是否存在；视觉还原、音画同步、文章接入和会员访问安全仍须实际验证。

当前已验证 Skill 结构和格式检查脚本，包括有效媒体及错误输入；完整生产链还需用新动效案例实际运行验证。
